"""مولّد تلقائياً — مكتبة eciespy لـ APL.

مكتبة ecies للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ecies، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ECIESPY_FUNCS = {
    "يسيس_إعداد_إعداد": "ecies.config.Config",
    "يسيس_ديكريبت": "ecies.decrypt",
    "يسيس_مفاتيح_بريفات_بريفات_مفتاح": "ecies.keys.private.PrivateKey",
    "يسيس_مفاتيح_بريفات_بريفات_مفتاح_إلى_صحيح": "ecies.keys.private.PrivateKey.to_int",
    "يسيس_مفاتيح_بريفات_بريفات_مفتاح_إلى_هيكس": "ecies.keys.private.PrivateKey.to_hex",
    "يسيس_مفاتيح_بريفات_بريفات_مفتاح_فروم_هيكس": "ecies.keys.private.PrivateKey.from_hex",
    "يسيس_مفاتيح_بريفات_بريفات_مفتاح_مولتيبلي": "ecies.keys.private.PrivateKey.multiply",
    "يسيس_مفاتيح_بريفات_بريفات_مفتاح_ينكابسولات": "ecies.keys.private.PrivateKey.encapsulate",
    "يسيس_مفاتيح_بوبليك_بوبليك_مفتاح": "ecies.keys.public.PublicKey",
    "يسيس_مفاتيح_بوبليك_بوبليك_مفتاح_إلى_بايتات": "ecies.keys.public.PublicKey.to_bytes",
    "يسيس_مفاتيح_بوبليك_بوبليك_مفتاح_إلى_هيكس": "ecies.keys.public.PublicKey.to_hex",
    "يسيس_مفاتيح_بوبليك_بوبليك_مفتاح_ديكابسولات": "ecies.keys.public.PublicKey.decapsulate",
    "يسيس_مفاتيح_بوبليك_بوبليك_مفتاح_فروم_هيكس": "ecies.keys.public.PublicKey.from_hex",
    "يسيس_مفاتيح_هيلبير_بايتات_إلى_صحيح": "ecies.keys.helper.bytes_to_int",
    "يسيس_مفاتيح_هيلبير_جلب_بوبليك_مفتاح": "ecies.keys.helper.get_public_key",
    "يسيس_مفاتيح_هيلبير_جلب_شاريد_بوينت": "ecies.keys.helper.get_shared_point",
    "يسيس_مفاتيح_هيلبير_جلب_فاليد_سيكريت": "ecies.keys.helper.get_valid_secret",
    "يسيس_مفاتيح_هيلبير_حشو_يث_بوبليك_مفتاح": "ecies.keys.helper.pad_eth_public_key",
    "يسيس_مفاتيح_هيلبير_كونفيرت_بوبليك_مفتاح": "ecies.keys.helper.convert_public_key",
    "يسيس_مفاتيح_هيلبير_هل_فاليد_سيكريت": "ecies.keys.helper.is_valid_secret",
    "يسيس_وتيلس_متماثل_سيم_ديكريبت": "ecies.utils.symmetric.sym_decrypt",
    "يسيس_وتيلس_متماثل_سيم_ينكريبت": "ecies.utils.symmetric.sym_encrypt",
    "يسيس_وتيلس_هاش_ديريف_مفتاح": "ecies.utils.hash.derive_key",
    "يسيس_وتيلس_هاش_شا_256": "ecies.utils.hash.sha256",
    "يسيس_وتيلس_هيكس_احذف_0_كس": "ecies.utils.hex.remove_0x",
    "يسيس_وتيلس_هيكس_ديكود_هيكس": "ecies.utils.hex.decode_hex",
    "يسيس_وتيلس_يث_إلى_يث_ادريس": "ecies.utils.eth.to_eth_address",
    "يسيس_وتيلس_يث_جينيرات_يث_مفتاح": "ecies.utils.eth.generate_eth_key",
    "يسيس_وتيلس_يث_كيكاك_256": "ecies.utils.eth.keccak256",
    "يسيس_وتيلس_يث_ينكود_تشيكسوم": "ecies.utils.eth.encode_checksum",
    "يسيس_وتيلس_يليبتيك_جينيرات_مفتاح": "ecies.utils.elliptic.generate_key",
    "يسيس_وتيلس_يليبتيك_ديكابسولات": "ecies.utils.elliptic.decapsulate",
    "يسيس_وتيلس_يليبتيك_كونفيرت_يث_بوبليك_مفتاح": "ecies.utils.elliptic.convert_eth_public_key",
    "يسيس_وتيلس_يليبتيك_هيكس_2_بك": "ecies.utils.elliptic.hex2pk",
    "يسيس_وتيلس_يليبتيك_هيكس_2_سك": "ecies.utils.elliptic.hex2sk",
    "يسيس_وتيلس_يليبتيك_ينكابسولات": "ecies.utils.elliptic.encapsulate",
    "يسيس_ينكريبت": "ecies.encrypt",
}

ECIESPY_CONSTS = {
    "يسيس_إعداد_كورفي2519_بوبليك_KEY_SIZE": "ecies.config.CURVE25519_PUBLIC_KEY_SIZE",
    "يسيس_إعداد_كومبريسيد_بوبليك_KEY_SIZE": "ecies.config.COMPRESSED_PUBLIC_KEY_SIZE",
    "يسيس_إعداد_ونكومبريسيد_بوبليك_KEY_SIZE": "ecies.config.UNCOMPRESSED_PUBLIC_KEY_SIZE",
    "يسيس_كونستس_AEAD_TAG_طول": "ecies.consts.AEAD_TAG_LENGTH",
    "يسيس_كونستس_ETH_بوبليك_KEY_طول": "ecies.consts.ETH_PUBLIC_KEY_LENGTH",
    "يسيس_كونستس_سيكريت_KEY_SIZE": "ecies.consts.SECRET_KEY_SIZE",
    "يسيس_كونستس_كستشاتشا20_NONCE_طول": "ecies.consts.XCHACHA20_NONCE_LENGTH",
    "يسيس_كونستس_كورفي2519_بوبليك_KEY_SIZE": "ecies.consts.CURVE25519_PUBLIC_KEY_SIZE",
    "يسيس_كونستس_كومبريسيد_بوبليك_KEY_SIZE": "ecies.consts.COMPRESSED_PUBLIC_KEY_SIZE",
    "يسيس_كونستس_ونكومبريسيد_بوبليك_KEY_SIZE": "ecies.consts.UNCOMPRESSED_PUBLIC_KEY_SIZE",
    "يسيس_مفاتيح_بوبليك_TYPE_تشيكينج": "ecies.keys.public.TYPE_CHECKING",
    "يسيس_مفاتيح_هيلبير_ETH_بوبليك_KEY_طول": "ecies.keys.helper.ETH_PUBLIC_KEY_LENGTH",
    "يسيس_مفاتيح_هيلبير_GROUP_ORDER_INT": "ecies.keys.helper.GROUP_ORDER_INT",
    "يسيس_مفاتيح_هيلبير_سيكريت_KEY_SIZE": "ecies.keys.helper.SECRET_KEY_SIZE",
    "يسيس_وتيلس_متماثل_AEAD_TAG_طول": "ecies.utils.symmetric.AEAD_TAG_LENGTH",
    "يسيس_وتيلس_متماثل_كستشاتشا20_NONCE_طول": "ecies.utils.symmetric.XCHACHA20_NONCE_LENGTH",
    "يسيس_وتيلس_يليبتيك_ETH_بوبليك_KEY_طول": "ecies.utils.elliptic.ETH_PUBLIC_KEY_LENGTH",
}

IMPORT_MODULES = ['ecies', 'ecies.config', 'ecies.consts', 'ecies.keys.helper', 'ecies.keys.private', 'ecies.keys.public', 'ecies.utils.elliptic', 'ecies.utils.eth', 'ecies.utils.hash', 'ecies.utils.hex', 'ecies.utils.symmetric']
IMPORT_CHECK = r"(?<![\w.])(?:ecies)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ECIESPY_HELP = [
    "# eciespy - مكتبة ecies للغة APL",
]

_ECIESPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _eciespy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ECIESPY_CONSTS:
        return ECIESPY_CONSTS[word]
    if word in ECIESPY_FUNCS:
        return ECIESPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ECIESPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ECIESPY_TOKEN.sub(_eciespy_replace, text)
