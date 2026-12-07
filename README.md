# مكتبة eciespy للغة APL

مكتبة ecies للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ecies`.

## التثبيت

```
عمار مكتبة تحميل eciespy
```

أو من داخل مشروعك:

```apl
استورد ecies
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ecies`، فلازم تكون متسطبة:

```
pip install eciespy
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 37، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يسيس_إعداد_إعداد` | `ecies.config.Config` | دالة |
| `يسيس_ديكريبت` | `ecies.decrypt` | دالة |
| `يسيس_مفاتيح_بريفات_بريفات_مفتاح` | `ecies.keys.private.PrivateKey` | دالة |
| `يسيس_مفاتيح_بريفات_بريفات_مفتاح_إلى_صحيح` | `ecies.keys.private.PrivateKey.to_int` | دالة |
| `يسيس_مفاتيح_بريفات_بريفات_مفتاح_إلى_هيكس` | `ecies.keys.private.PrivateKey.to_hex` | دالة |
| `يسيس_مفاتيح_بريفات_بريفات_مفتاح_فروم_هيكس` | `ecies.keys.private.PrivateKey.from_hex` | دالة |
| `يسيس_مفاتيح_بريفات_بريفات_مفتاح_مولتيبلي` | `ecies.keys.private.PrivateKey.multiply` | دالة |
| `يسيس_مفاتيح_بريفات_بريفات_مفتاح_ينكابسولات` | `ecies.keys.private.PrivateKey.encapsulate` | دالة |
| `يسيس_مفاتيح_بوبليك_بوبليك_مفتاح` | `ecies.keys.public.PublicKey` | دالة |
| `يسيس_مفاتيح_بوبليك_بوبليك_مفتاح_إلى_بايتات` | `ecies.keys.public.PublicKey.to_bytes` | دالة |
| `يسيس_مفاتيح_بوبليك_بوبليك_مفتاح_إلى_هيكس` | `ecies.keys.public.PublicKey.to_hex` | دالة |
| `يسيس_مفاتيح_بوبليك_بوبليك_مفتاح_ديكابسولات` | `ecies.keys.public.PublicKey.decapsulate` | دالة |
| `يسيس_مفاتيح_بوبليك_بوبليك_مفتاح_فروم_هيكس` | `ecies.keys.public.PublicKey.from_hex` | دالة |
| `يسيس_مفاتيح_هيلبير_بايتات_إلى_صحيح` | `ecies.keys.helper.bytes_to_int` | دالة |
| `يسيس_مفاتيح_هيلبير_جلب_بوبليك_مفتاح` | `ecies.keys.helper.get_public_key` | دالة |
| `يسيس_مفاتيح_هيلبير_جلب_شاريد_بوينت` | `ecies.keys.helper.get_shared_point` | دالة |
| `يسيس_مفاتيح_هيلبير_جلب_فاليد_سيكريت` | `ecies.keys.helper.get_valid_secret` | دالة |
| `يسيس_مفاتيح_هيلبير_حشو_يث_بوبليك_مفتاح` | `ecies.keys.helper.pad_eth_public_key` | دالة |
| `يسيس_مفاتيح_هيلبير_كونفيرت_بوبليك_مفتاح` | `ecies.keys.helper.convert_public_key` | دالة |
| `يسيس_مفاتيح_هيلبير_هل_فاليد_سيكريت` | `ecies.keys.helper.is_valid_secret` | دالة |
| `يسيس_وتيلس_متماثل_سيم_ديكريبت` | `ecies.utils.symmetric.sym_decrypt` | دالة |
| `يسيس_وتيلس_متماثل_سيم_ينكريبت` | `ecies.utils.symmetric.sym_encrypt` | دالة |
| `يسيس_وتيلس_هاش_ديريف_مفتاح` | `ecies.utils.hash.derive_key` | دالة |
| `يسيس_وتيلس_هاش_شا_256` | `ecies.utils.hash.sha256` | دالة |
| `يسيس_وتيلس_هيكس_احذف_0_كس` | `ecies.utils.hex.remove_0x` | دالة |
| `يسيس_وتيلس_هيكس_ديكود_هيكس` | `ecies.utils.hex.decode_hex` | دالة |
| `يسيس_وتيلس_يث_إلى_يث_ادريس` | `ecies.utils.eth.to_eth_address` | دالة |
| `يسيس_وتيلس_يث_جينيرات_يث_مفتاح` | `ecies.utils.eth.generate_eth_key` | دالة |
| `يسيس_وتيلس_يث_كيكاك_256` | `ecies.utils.eth.keccak256` | دالة |
| `يسيس_وتيلس_يث_ينكود_تشيكسوم` | `ecies.utils.eth.encode_checksum` | دالة |
| `يسيس_وتيلس_يليبتيك_جينيرات_مفتاح` | `ecies.utils.elliptic.generate_key` | دالة |
| `يسيس_وتيلس_يليبتيك_ديكابسولات` | `ecies.utils.elliptic.decapsulate` | دالة |
| `يسيس_وتيلس_يليبتيك_كونفيرت_يث_بوبليك_مفتاح` | `ecies.utils.elliptic.convert_eth_public_key` | دالة |
| `يسيس_وتيلس_يليبتيك_هيكس_2_بك` | `ecies.utils.elliptic.hex2pk` | دالة |
| `يسيس_وتيلس_يليبتيك_هيكس_2_سك` | `ecies.utils.elliptic.hex2sk` | دالة |
| `يسيس_وتيلس_يليبتيك_ينكابسولات` | `ecies.utils.elliptic.encapsulate` | دالة |
| `يسيس_ينكريبت` | `ecies.encrypt` | دالة |
| `يسيس_إعداد_كورفي2519_بوبليك_KEY_SIZE` | `ecies.config.CURVE25519_PUBLIC_KEY_SIZE` | ثابت |
| `يسيس_إعداد_كومبريسيد_بوبليك_KEY_SIZE` | `ecies.config.COMPRESSED_PUBLIC_KEY_SIZE` | ثابت |
| `يسيس_إعداد_ونكومبريسيد_بوبليك_KEY_SIZE` | `ecies.config.UNCOMPRESSED_PUBLIC_KEY_SIZE` | ثابت |
| `يسيس_كونستس_AEAD_TAG_طول` | `ecies.consts.AEAD_TAG_LENGTH` | ثابت |
| `يسيس_كونستس_ETH_بوبليك_KEY_طول` | `ecies.consts.ETH_PUBLIC_KEY_LENGTH` | ثابت |
| `يسيس_كونستس_سيكريت_KEY_SIZE` | `ecies.consts.SECRET_KEY_SIZE` | ثابت |
| `يسيس_كونستس_كستشاتشا20_NONCE_طول` | `ecies.consts.XCHACHA20_NONCE_LENGTH` | ثابت |
| `يسيس_كونستس_كورفي2519_بوبليك_KEY_SIZE` | `ecies.consts.CURVE25519_PUBLIC_KEY_SIZE` | ثابت |
| `يسيس_كونستس_كومبريسيد_بوبليك_KEY_SIZE` | `ecies.consts.COMPRESSED_PUBLIC_KEY_SIZE` | ثابت |
| `يسيس_كونستس_ونكومبريسيد_بوبليك_KEY_SIZE` | `ecies.consts.UNCOMPRESSED_PUBLIC_KEY_SIZE` | ثابت |
| `يسيس_مفاتيح_بوبليك_TYPE_تشيكينج` | `ecies.keys.public.TYPE_CHECKING` | ثابت |
| `يسيس_مفاتيح_هيلبير_ETH_بوبليك_KEY_طول` | `ecies.keys.helper.ETH_PUBLIC_KEY_LENGTH` | ثابت |
| `يسيس_مفاتيح_هيلبير_GROUP_ORDER_INT` | `ecies.keys.helper.GROUP_ORDER_INT` | ثابت |
| `يسيس_مفاتيح_هيلبير_سيكريت_KEY_SIZE` | `ecies.keys.helper.SECRET_KEY_SIZE` | ثابت |
| `يسيس_وتيلس_متماثل_AEAD_TAG_طول` | `ecies.utils.symmetric.AEAD_TAG_LENGTH` | ثابت |
| `يسيس_وتيلس_متماثل_كستشاتشا20_NONCE_طول` | `ecies.utils.symmetric.XCHACHA20_NONCE_LENGTH` | ثابت |
| `يسيس_وتيلس_يليبتيك_ETH_بوبليك_KEY_طول` | `ecies.utils.elliptic.ETH_PUBLIC_KEY_LENGTH` | ثابت |
