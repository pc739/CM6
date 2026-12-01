#!/usr/bin/env python3
"""解一个中央目录丢失的 zip：按本地文件头逐条扫描，用 zlib 流的 unused_data 反推压缩长度。

用法: python3 extract_broken_zip.py <坏包.zip> <输出目录>
"""
import os
import sys
import zlib
import struct

def extract(src, dst):
    data = open(src, 'rb').read()
    pos = 0
    n = 0
    fail = 0
    total = len(data)
    while pos < total - 4:
        if data[pos:pos + 4] != b'PK\x03\x04':
            pos += 1
            continue
        try:
            (ver, flags, method, mtime, mdate, crc, csize, usize,
             nlen, elen) = struct.unpack('<HHHHHIIIHH', data[pos + 4:pos + 30])
        except struct.error:
            break
        name = data[pos + 30:pos + 30 + nlen].decode('utf-8', 'replace')
        start = pos + 30 + nlen + elen
        if method == 0:
            payload = data[start:start + csize]
        elif method == 8:
            d = zlib.decompressobj(-15)
            payload = d.decompress(data[start:])
            consumed = (len(data) - start) - len(d.unused_data)
            payload = payload[:usize]
        else:
            pos += 4
            continue
        out = os.path.join(dst, name)
        try:
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, 'wb') as f:
                f.write(payload)
            mode = (data[pos + 6:pos + 8])
            n += 1
            nextpos = start + (consumed if method == 8 else csize)
        except Exception:
            fail += 1
            nextpos = start + (consumed if method == 8 else csize)
        pos = nextpos
    print('extracted %d, failed %d' % (n, fail))

if __name__ == '__main__':
    extract(sys.argv[1], sys.argv[2])
