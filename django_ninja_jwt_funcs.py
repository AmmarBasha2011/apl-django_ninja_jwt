"""مولّد تلقائياً — مكتبة django_ninja_jwt لـ APL.

مكتبة ninja_jwt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ninja_jwt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_NINJA_JWT_FUNCS = {
    "نينجا_جوت_توكين_بلاكليست_ابس_توكين_بلاكليست_إعداد": "ninja_jwt.token_blacklist.apps.TokenBlacklistConfig",
    "نينجا_جوت_توكين_بلاكليست_ميجراتيونس_0002_اوتستاندينجتوكين_جتي_هيكس_ميجراتيون": "ninja_jwt.token_blacklist.migrations.0002_outstandingtoken_jti_hex.Migration",
    "نينجا_جوت_توكين_بلاكليست_ميجراتيونس_0003_اوتو_20171017_2007_اعكس_بوبولات_جتي_هيكس": "ninja_jwt.token_blacklist.migrations.0003_auto_20171017_2007.reverse_populate_jti_hex",
    "نينجا_جوت_توكين_بلاكليست_ميجراتيونس_0003_اوتو_20171017_2007_بوبولات_جتي_هيكس": "ninja_jwt.token_blacklist.migrations.0003_auto_20171017_2007.populate_jti_hex",
    "نينجا_جوت_توكين_بلاكليست_ميجراتيونس_0003_اوتو_20171017_2007_ميجراتيون": "ninja_jwt.token_blacklist.migrations.0003_auto_20171017_2007.Migration",
    "نينجا_جوت_توكين_بلاكليست_ميجراتيونس_0004_اوتو_20171017_2013_ميجراتيون": "ninja_jwt.token_blacklist.migrations.0004_auto_20171017_2013.Migration",
    "نينجا_جوت_توكين_بلاكليست_ميجراتيونس_0005_احذف_اوتستاندينجتوكين_جتي_ميجراتيون": "ninja_jwt.token_blacklist.migrations.0005_remove_outstandingtoken_jti.Migration",
    "نينجا_جوت_توكين_بلاكليست_ميجراتيونس_0006_اوتو_20171017_2113_ميجراتيون": "ninja_jwt.token_blacklist.migrations.0006_auto_20171017_2113.Migration",
    "نينجا_جوت_توكين_بلاكليست_ميجراتيونس_0008_ميجرات_إلى_بيجاوتوفيلد_ميجراتيون": "ninja_jwt.token_blacklist.migrations.0008_migrate_to_bigautofield.Migration",
    "نينجا_جوت_توكين_بلاكليست_ميجراتيونس_0010_فيكس_ميجرات_إلى_بيجاوتوفيلد_ميجراتيون": "ninja_jwt.token_blacklist.migrations.0010_fix_migrate_to_bigautofield.Migration",
    "نينجا_جوت_توكين_بلاكليست_ميجراتيونس_0011_لينيريزيس_هيستوري_ميجراتيون": "ninja_jwt.token_blacklist.migrations.0011_linearizes_history.Migration",
    "نينجا_جوت_كومبات_ريموفيد_ين_دجانجو_20_وارنينج": "ninja_jwt.compat.RemovedInDjango20Warning",
    "نينجا_جوت_كومبات_كالابل_منطقي": "ninja_jwt.compat.CallableBool",
}

DJANGO_NINJA_JWT_CONSTS = {
}

IMPORT_MODULES = ['ninja_jwt', 'ninja_jwt.compat', 'ninja_jwt.token_blacklist.apps', 'ninja_jwt.token_blacklist.migrations.0002_outstandingtoken_jti_hex', 'ninja_jwt.token_blacklist.migrations.0003_auto_20171017_2007', 'ninja_jwt.token_blacklist.migrations.0004_auto_20171017_2013', 'ninja_jwt.token_blacklist.migrations.0005_remove_outstandingtoken_jti', 'ninja_jwt.token_blacklist.migrations.0006_auto_20171017_2113', 'ninja_jwt.token_blacklist.migrations.0008_migrate_to_bigautofield', 'ninja_jwt.token_blacklist.migrations.0010_fix_migrate_to_bigautofield', 'ninja_jwt.token_blacklist.migrations.0011_linearizes_history']
IMPORT_CHECK = r"(?<![\w.])(?:ninja_jwt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_NINJA_JWT_HELP = [
    "# django_ninja_jwt - مكتبة ninja_jwt للغة APL",
]

_DJANGO_NINJA_JWT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_ninja_jwt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_NINJA_JWT_CONSTS:
        return DJANGO_NINJA_JWT_CONSTS[word]
    if word in DJANGO_NINJA_JWT_FUNCS:
        return DJANGO_NINJA_JWT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_NINJA_JWT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_NINJA_JWT_TOKEN.sub(_django_ninja_jwt_replace, text)
