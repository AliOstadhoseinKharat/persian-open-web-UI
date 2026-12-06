from __future__ import annotations

import errno
from enum import Enum

_ERRNO_MESSAGES = {
    errno.ENAMETOOLONG: 'نام فایل بیش از حد طولانی است.',
    errno.ENOSPC: 'فضای ذخیره‌سازی سرور پر شده است.',
    errno.EDQUOT: 'سهمیه فضای ذخیره‌سازی سرور تمام شده است.',
    errno.EACCES: 'فضای ذخیره‌سازی سرور قابل نوشتن نیست.',
    errno.EPERM: 'فضای ذخیره‌سازی سرور قابل نوشتن نیست.',
    errno.EROFS: 'فضای ذخیره‌سازی سرور قابل نوشتن نیست.',
}


def _error_message(err='', fallback='') -> str:
    if not err:
        return 'مشکلی پیش آمد.'
    if isinstance(err, OSError) and err.errno in _ERRNO_MESSAGES:
        return f'[ERROR: {_ERRNO_MESSAGES[err.errno]}]'
    if isinstance(err, Exception):
        return f'[ERROR: {fallback}]' if fallback else 'مشکلی پیش آمد.'
    return f'[ERROR: {err}]'


class MESSAGES(str, Enum):
    DEFAULT = lambda msg='': f'{msg if msg else ""}'
    MODEL_ADDED = lambda model='': f'مدل «{model}» با موفقیت اضافه شد.'
    MODEL_DELETED = lambda model='': f'مدل «{model}» با موفقیت حذف شد.'


class WEBHOOK_MESSAGES(str, Enum):
    DEFAULT = lambda msg='': f'{msg if msg else ""}'
    USER_SIGNUP = lambda username='': f'کاربر جدید ثبت‌نام کرد: {username}' if username else 'کاربر جدید ثبت‌نام کرد'


class ERROR_MESSAGES(str, Enum):
    def __str__(self) -> str:
        return super().__str__()

    DEFAULT = _error_message
    ENV_VAR_NOT_FOUND = 'متغیر محیطی ضروری پیدا نشد. اجرا متوقف می‌شود.'
    CREATE_USER_ERROR = 'هنگام ساخت حساب مشکلی پیش آمد. لطفاً بعداً دوباره تلاش کنید. اگر مشکل ادامه داشت، با پشتیبانی تماس بگیرید.'
    DELETE_USER_ERROR = 'هنگام حذف کاربر مشکلی پیش آمد. لطفاً دوباره تلاش کنید.'
    EMAIL_MISMATCH = 'این ایمیل با ایمیل ثبت‌شده در سرویس‌دهنده یکسان نیست. ایمیل را بررسی کنید و دوباره تلاش کنید.'
    EMAIL_TAKEN = 'این ایمیل قبلاً ثبت شده است. با حساب موجود وارد شوید یا ایمیل دیگری انتخاب کنید.'
    USERNAME_TAKEN = 'این نام کاربری قبلاً ثبت شده است. نام کاربری دیگری انتخاب کنید.'
    PASSWORD_TOO_LONG = 'رمز عبور بیش از حد طولانی است. رمز عبور باید کمتر از ۷۲ بایت باشد.'
    COMMAND_TAKEN = 'این دستور قبلاً ثبت شده است. دستور دیگری انتخاب کنید.'
    FILE_EXISTS = 'این فایل قبلاً ثبت شده است. فایل دیگری انتخاب کنید.'

    ID_TAKEN = 'این شناسه قبلاً ثبت شده است. شناسه دیگری انتخاب کنید.'
    MODEL_ID_TAKEN = 'شناسه این مدل قبلاً ثبت شده است. شناسه مدل دیگری انتخاب کنید.'
    NAME_TAG_TAKEN = 'این برچسب نام قبلاً ثبت شده است. برچسب دیگری انتخاب کنید.'
    MODEL_ID_TOO_LONG = 'شناسه مدل بیش از حد طولانی است. شناسه مدل باید کمتر از ۲۵۶ نویسه باشد.'

    INVALID_TOKEN = 'نشست شما منقضی شده یا توکن نامعتبر است. لطفاً دوباره وارد شوید.'
    INVALID_CRED = 'ایمیل یا رمز عبور نادرست است. املا را بررسی کنید و دوباره وارد شوید.'
    OAUTH_LOGIN_FAILED = 'ورود با سرویس هویت ناموفق بود. لطفاً با مدیر سامانه تماس بگیرید.'
    INVALID_EMAIL_FORMAT = 'قالب ایمیل نامعتبر است. یک نشانی معتبر وارد کنید (مانند yourname@example.com).'
    INCORRECT_PASSWORD = 'رمز عبور نادرست است. املا را بررسی کنید و دوباره تلاش کنید.'
    INVALID_TRUSTED_HEADER = 'سرویس‌دهنده سرآیند مورد اعتماد را ارسال نکرده است. لطفاً با مدیر سامانه تماس بگیرید.'

    EXISTING_USERS = 'نمی‌توان احراز هویت را خاموش کرد چون کاربرانی وجود دارند. برای غیرفعال کردن WEBUI_AUTH، رابط وب نباید هیچ کاربر موجودی داشته باشد و باید نصب تازه باشد.'

    UNAUTHORIZED = 'دسترسی غیرمجاز'
    ACCESS_PROHIBITED = 'اجازه دسترسی به این مورد را ندارید. لطفاً با مدیر سامانه تماس بگیرید.'
    ACTION_PROHIBITED = 'این عمل به دلیل محدودیت امنیتی مجاز نیست.'

    FILE_NOT_SENT = 'FILE_NOT_SENT'
    FILE_NOT_SUPPORTED = 'قالب فایلی که می‌خواهید بارگذاری کنید پشتیبانی نمی‌شود. فایلی با قالب پشتیبانی‌شده بارگذاری کنید و دوباره تلاش کنید.'

    NOT_FOUND = 'موردی که به دنبال آن هستید پیدا نشد.'
    USER_NOT_FOUND = 'موردی که به دنبال آن هستید پیدا نشد.'
    API_KEY_NOT_FOUND = 'کلید API موجود نیست. برای استفاده از این قابلیت یک کلید API معتبر وارد کنید.'
    API_KEY_NOT_ALLOWED = 'استفاده از کلید API در این محیط فعال نیست.'

    MALICIOUS = 'فعالیت غیرعادی شناسایی شد. چند دقیقه دیگر دوباره تلاش کنید.'

    PANDOC_NOT_INSTALLED = 'Pandoc روی سرور نصب نیست. لطفاً با مدیر سامانه تماس بگیرید.'
    INCORRECT_FORMAT = lambda err='': f'قالب نامعتبر است. لطفاً از قالب درست استفاده کنید{err}'
    RATE_LIMIT_EXCEEDED = 'تعداد درخواست‌ها از حد مجاز گذشته است.'

    MODEL_NOT_FOUND = lambda name='': f'مدل «{name}» پیدا نشد'
    OPENAI_NOT_FOUND = lambda name='': 'API اوپن‌ای‌آی پیدا نشد'
    OLLAMA_NOT_FOUND = 'اتصال به Ollama برقرار نشد'
    CREATE_API_KEY_ERROR = 'هنگام ساخت کلید API مشکلی پیش آمد. لطفاً بعداً دوباره تلاش کنید. اگر مشکل ادامه داشت، با پشتیبانی تماس بگیرید.'
    API_KEY_CREATION_NOT_ALLOWED = 'ساخت کلید API در این محیط مجاز نیست.'

    EMPTY_CONTENT = 'محتوا خالی است. پیش از ادامه، متن یا داده‌ای وارد کنید.'

    DB_NOT_SQLITE = 'این قابلیت فقط با پایگاه‌داده SQLite در دسترس است.'

    INVALID_URL = 'نشانی واردشده نامعتبر است. آن را بررسی کنید و دوباره تلاش کنید.'

    COMPRESSED_RESPONSE = 'پاسخ سرور فشرده است و پذیرفته نمی‌شود.'

    WEB_SEARCH_ERROR = 'هنگام جست‌وجوی وب مشکلی پیش آمد.'

    OLLAMA_API_DISABLED = 'API اولاما غیرفعال است. برای استفاده از این قابلیت آن را فعال کنید.'

    FILE_TOO_LARGE = lambda size='': f'حجم فایل بیش از حد مجاز است. فایلی کوچک‌تر از {size} بارگذاری کنید.'

    DUPLICATE_CONTENT = 'محتوای تکراری شناسایی شد. محتوای یکتا وارد کنید.'
    FILE_NOT_PROCESSED = 'محتوای استخراج‌شده این فایل در دسترس نیست. پیش از ادامه، فایل را پردازش کنید.'

    INVALID_PASSWORD = lambda err='': err if err else 'رمز عبور شرایط لازم را ندارد.'

    AUTOMATION_LIMIT_EXCEEDED = lambda size='': f'سقف خودکارسازی پر شده است ({size})'
    AUTOMATION_TOO_FREQUENT = lambda interval='': f'زمان‌بندی بیش از حد تکرار می‌شود. کمترین فاصله {interval} ثانیه است.'
    AUTOMATION_INVALID_RRULE = lambda err='': f'قاعده تکرار نامعتبر است: {err}'
    AUTOMATION_NO_FUTURE_RUNS = 'این قاعده تکرار، اجرای آینده‌ای ندارد'
    AUTOMATION_COUNT_REQUIRES_DTSTART = 'قاعده تکرار با COUNT به یک خط DTSTART صریح نیاز دارد تا بازه رخدادها مشخص شود'
    CALENDAR_RRULE_TOO_FREQUENT = 'رویدادهای تکراری نمی‌توانند بیش از یک‌بار در روز تکرار شوند'

    FEATURE_DISABLED = lambda name='': f'{name} غیرفعال است'
    INPUT_TOO_LONG = lambda size='': f'متن ورودی از حداکثر طول {size} بیشتر است'
    # LICENSE covers this Open WebUI error identifier.
    # Do not alter, remove, obscure, or replace it except as LICENSE permits:
    # https://docs.openwebui.com/license.
    SERVER_CONNECTION_ERROR = 'Open WebUI: Server Connection Error'
    REQUIRED_FIELD_EMPTY = lambda name='': f'فیلد ضروری {name} خالی است'
    OAUTH_NOT_CONFIGURED = lambda name='': f'سرویس‌دهنده «{name}» پیکربندی نشده است'


class TASKS(str, Enum):
    def __str__(self) -> str:
        return super().__str__()

    DEFAULT = lambda task='': f'{task if task else "generation"}'
    TITLE_GENERATION = 'title_generation'
    FOLLOW_UP_GENERATION = 'follow_up_generation'
    TAGS_GENERATION = 'tags_generation'
    EMOJI_GENERATION = 'emoji_generation'
    QUERY_GENERATION = 'query_generation'
    IMAGE_PROMPT_GENERATION = 'image_prompt_generation'
    AUTOCOMPLETE_GENERATION = 'autocomplete_generation'
    FUNCTION_CALLING = 'function_calling'
    MOA_RESPONSE_GENERATION = 'moa_response_generation'
