from flask import Flask, render_template, request
app = Flask(__name__)

# 首页路由
@app.route('/')
def index():
    return render_template('index.html')

# 导入必需库
import bitcoin as byc
import hashlib
import binascii

# 生成随机私钥
@app.route('/create')
def do_create():
    return byc.random_key()

# 手动实现：公钥 -> 公钥哈希 (RIPEMD160)
def pubkey_to_hash(pubkey):
    pubkey_bytes = binascii.unhexlify(pubkey)
    sha256 = hashlib.sha256(pubkey_bytes).digest()
    ripemd160 = hashlib.new('ripemd160', sha256).digest()
    return binascii.hexlify(ripemd160).decode()

# Base58 编码（手动实现，彻底解决库兼容问题）
def base58encode(s):
    alphabet = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
    num = int.from_bytes(s, 'big')
    encode = ''
    while num > 0:
        num, mod = divmod(num, 58)
        encode = alphabet[mod] + encode
    for c in s:
        if c == 0:
            encode = '1' + encode
        else:
            break
    return encode

# 手动实现：公钥哈希 -> 比特币地址
def hash_to_address(pubkey_hash_hex):
    # 版本号 0x00 代表比特币主网地址
    version = b'\x00'
    pubkey_hash = binascii.unhexlify(pubkey_hash_hex)
    data = version + pubkey_hash
    # 双SHA256 计算校验和
    checksum = hashlib.sha256(hashlib.sha256(data).digest()).digest()[:4]
    # 拼接并进行base58编码
    address = base58encode(data + checksum)
    return address

# 处理所有转换
@app.route('/doGet')
def do_get():
    prik = request.args.get('prik', '').strip()
    cmd = request.args.get('cmd', '')

    if not prik:
        return "❌ 错误：私钥不能为空！"

<<<<<<< HEAD
    try:
        # 1 压缩私钥
        # Answerer by Mr.Feng Fu:
        if cmd == 'toPrikComp':
            return prik + '01'

        # 2 私钥转WIF
        # Answerer by : Lan Jianamu
        elif cmd == 'toPrikWif':
            return byc.encode_privkey(prik, 'wif')

        # 3 私钥转普通公钥
        # Answerer by : Zhang Hongwu
        elif cmd == 'toPubk':
            return byc.privkey_to_pubkey(prik)
=======
    # 2、私钥转 WIF 格式 | Convert private key to WIF format
    # Answerer by :
    elif cmd == 'toPrikWif':
        
        return

        # hongwuzhang
        # 3、私钥转普通公钥 | Convert private key to uncompressed public key
    elif cmd == 'toPubk':
        return byc.privtopub(prik)
    # hongwuzhang
    # 4、私钥转压缩公钥 | Convert private key to compressed public key
    elif cmd == 'toPubkComp':
        return byc.compress(byc.privtopub(prik))
>>>>>>> 1b9a7b8911652ccc32f2dca4f030e29459ede4bb

        # 4 私钥转压缩公钥
        # Answerer by : Shao Yingfang
        elif cmd == 'toPubkComp':
            comp_prik = prik + '01'
            return byc.privkey_to_pubkey(comp_prik)

        # 5 私钥转公钥哈希
        # Answerer by : Feng Fu
        elif cmd == 'toPubkHash':
            pub = byc.privkey_to_pubkey(prik)
            return pubkey_to_hash(pub)

        # 6 私钥转普通地址
        # Answerer by : Lan Jianamu
        elif cmd == 'toAddr':
            pub = byc.privkey_to_pubkey(prik)
            h = pubkey_to_hash(pub)
            return hash_to_address(h)

        # 7 私钥转压缩地址
        # Answerer by : Shao Yingfang
        elif cmd == 'toAddrComp':
            comp_prik = prik + '01'
            pub_comp = byc.privkey_to_pubkey(comp_prik)
            h = pubkey_to_hash(pub_comp)
            return hash_to_address(h)

        else:
            return "❌ 无效命令"

    except Exception as e:
        return f"❌ 错误：{str(e)}"

if __name__ == '__main__':
    app.run(port=8080, debug=True)