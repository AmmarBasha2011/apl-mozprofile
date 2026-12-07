"""مولّد تلقائياً — مكتبة mozprofile لـ APL.

مكتبة mozprofile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mozprofile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOZPROFILE_FUNCS = {
    "موزبروفيل_ادونس_ادون_فورمات_خطأ": "mozprofile.addons.AddonFormatError",
    "موزبروفيل_ادونس_ادون_ماناجير": "mozprofile.addons.AddonManager",
    "موزبروفيل_ادونس_ادون_ماناجير_احذف_ادون": "mozprofile.addons.AddonManager.remove_addon",
    "موزبروفيل_ادونس_ادون_ماناجير_ادون_ديتيلس": "mozprofile.addons.AddonManager.addon_details",
    "موزبروفيل_ادونس_ادون_ماناجير_جلب_ادون_مسار": "mozprofile.addons.AddonManager.get_addon_path",
    "موزبروفيل_ادونس_ادون_ماناجير_كلين": "mozprofile.addons.AddonManager.clean",
    "موزبروفيل_ادونس_ادون_ماناجير_هل_ادون": "mozprofile.addons.AddonManager.is_addon",
    "موزبروفيل_ادونس_ادون_ماناجير_ينستال": "mozprofile.addons.AddonManager.install",
    "موزبروفيل_بروفيل_أساس_بروفيل": "mozprofile.profile.BaseProfile",
    "موزبروفيل_بروفيل_أساس_بروفيل_ريسيت": "mozprofile.profile.BaseProfile.reset",
    "موزبروفيل_بروفيل_أساس_بروفيل_ضبط_بريفيرينسيس": "mozprofile.profile.BaseProfile.set_preferences",
    "موزبروفيل_بروفيل_أساس_بروفيل_كلون": "mozprofile.profile.BaseProfile.clone",
    "موزبروفيل_بروفيل_أساس_بروفيل_كلينوب": "mozprofile.profile.BaseProfile.cleanup",
    "موزبروفيل_بروفيل_أساس_بروفيل_ميرج": "mozprofile.profile.BaseProfile.merge",
    "موزبروفيل_بروفيل_أساس_بروفيل_يكسيستس": "mozprofile.profile.BaseProfile.exists",
    "موزبروفيل_بروفيل_إنشاء_بروفيل": "mozprofile.profile.create_profile",
    "موزبروفيل_بروفيل_بروفيل": "mozprofile.profile.Profile",
    "موزبروفيل_بروفيل_بروفيل_اسحب_بريفيرينسيس": "mozprofile.profile.Profile.pop_preferences",
    "موزبروفيل_بروفيل_بروفيل_سوماري": "mozprofile.profile.Profile.summary",
    "موزبروفيل_بروفيل_بروفيل_ضبط_بروكسي": "mozprofile.profile.Profile.set_proxy",
    "موزبروفيل_بروفيل_بروفيل_ضبط_بريفيرينسيس": "mozprofile.profile.Profile.set_preferences",
    "موزبروفيل_بروفيل_بروفيل_ضبط_بيرسيستينت_بريفيرينسيس": "mozprofile.profile.Profile.set_persistent_preferences",
    "موزبروفيل_بروفيل_بروفيل_كلين_بريفيرينسيس": "mozprofile.profile.Profile.clean_preferences",
    "موزبروفيل_بروفيل_بروفيل_كلينوب": "mozprofile.profile.Profile.cleanup",
    "موزبروفيل_بروفيل_تشروم_بروفيل": "mozprofile.profile.ChromeProfile",
    "موزبروفيل_بروفيل_تشروميوم_بروفيل": "mozprofile.profile.ChromiumProfile",
    "موزبروفيل_بروفيل_تشروميوم_بروفيل_ضبط_بريفيرينسيس": "mozprofile.profile.ChromiumProfile.set_preferences",
    "موزبروفيل_بروفيل_ثونديربيرد_بروفيل": "mozprofile.profile.ThunderbirdProfile",
    "موزبروفيل_بروفيل_فيريفوكس_بروفيل": "mozprofile.profile.FirefoxProfile",
    "موزبروفيل_بريفس_بريفيرينسيس": "mozprofile.prefs.Preferences",
    "موزبروفيل_بريفس_بريفيرينسيس_أضف": "mozprofile.prefs.Preferences.add",
    "موزبروفيل_بريفس_بريفيرينسيس_أضف_ملف": "mozprofile.prefs.Preferences.add_file",
    "موزبروفيل_بريفس_بريفيرينسيس_اقرأ": "mozprofile.prefs.Preferences.read",
    "موزبروفيل_بريفس_بريفيرينسيس_اقرأ_بريفس": "mozprofile.prefs.Preferences.read_prefs",
    "موزبروفيل_بريفس_بريفيرينسيس_اقرأ_جسون": "mozprofile.prefs.Preferences.read_json",
    "موزبروفيل_بريفس_بريفيرينسيس_اقرأ_خطأ": "mozprofile.prefs.PreferencesReadError",
    "موزبروفيل_بريفس_بريفيرينسيس_اقرأ_يني": "mozprofile.prefs.Preferences.read_ini",
    "موزبروفيل_بريفس_بريفيرينسيس_اكتب": "mozprofile.prefs.Preferences.write",
    "موزبروفيل_بريفس_بريفيرينسيس_كاست": "mozprofile.prefs.Preferences.cast",
    "موزبروفيل_بيرميسيونس_باد_بورت_لوكاتيون_خطأ": "mozprofile.permissions.BadPortLocationError",
    "موزبروفيل_بيرميسيونس_بيرميسيونس": "mozprofile.permissions.Permissions",
    "موزبروفيل_بيرميسيونس_بيرميسيونس_باك_بريفس": "mozprofile.permissions.Permissions.pac_prefs",
    "موزبروفيل_بيرميسيونس_بيرميسيونس_نيتورك_بريفس": "mozprofile.permissions.Permissions.network_prefs",
    "موزبروفيل_بيرميسيونس_دوبليكات_لوكاتيون_خطأ": "mozprofile.permissions.DuplicateLocationError",
    "موزبروفيل_بيرميسيونس_سيرفير_لوكاتيونس": "mozprofile.permissions.ServerLocations",
    "موزبروفيل_بيرميسيونس_سيرفير_لوكاتيونس_أضف": "mozprofile.permissions.ServerLocations.add",
    "موزبروفيل_بيرميسيونس_سيرفير_لوكاتيونس_أضف_هوست": "mozprofile.permissions.ServerLocations.add_host",
    "موزبروفيل_بيرميسيونس_سيرفير_لوكاتيونس_اقرأ": "mozprofile.permissions.ServerLocations.read",
    "موزبروفيل_بيرميسيونس_لوكاتيون": "mozprofile.permissions.Location",
    "موزبروفيل_بيرميسيونس_لوكاتيون_خطأ": "mozprofile.permissions.LocationError",
    "موزبروفيل_بيرميسيونس_لوكاتيون_هل_يكوال": "mozprofile.permissions.Location.isEqual",
    "موزبروفيل_بيرميسيونس_لوكاتيون_ورل": "mozprofile.permissions.Location.url",
    "موزبروفيل_بيرميسيونس_لوكاتيونس_سينتاكس_خطأ": "mozprofile.permissions.LocationsSyntaxError",
    "موزبروفيل_بيرميسيونس_مولتيبل_بريماري_لوكاتيونس_خطأ": "mozprofile.permissions.MultiplePrimaryLocationsError",
    "موزبروفيل_بيرميسيونس_ميسينج_بريماري_لوكاتيون_خطأ": "mozprofile.permissions.MissingPrimaryLocationError",
    "موزبروفيل_عرض_عرض_بروفيل": "mozprofile.view.view_profile",
}

MOZPROFILE_CONSTS = {
}

IMPORT_MODULES = ['mozprofile', 'mozprofile.addons', 'mozprofile.cli', 'mozprofile.diff', 'mozprofile.permissions', 'mozprofile.prefs', 'mozprofile.profile', 'mozprofile.view']
IMPORT_CHECK = r"(?<![\w.])(?:mozprofile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOZPROFILE_HELP = [
    "# mozprofile - مكتبة mozprofile للغة APL",
]

_MOZPROFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mozprofile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOZPROFILE_CONSTS:
        return MOZPROFILE_CONSTS[word]
    if word in MOZPROFILE_FUNCS:
        return MOZPROFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOZPROFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOZPROFILE_TOKEN.sub(_mozprofile_replace, text)
