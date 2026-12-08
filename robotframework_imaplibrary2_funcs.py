"""مولّد تلقائياً — مكتبة robotframework_imaplibrary2 لـ APL.

مكتبة ImapLibrary2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ImapLibrary2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROBOTFRAMEWORK_IMAPLIBRARY2_FUNCS = {
    "يماب_ليبراري_2_فيرسيون_جلب_فيرسيون": "ImapLibrary2.version.get_version",
    "يماب_ليبراري_2_يماب_بروكسي_IMAP_4_SSL_بروكسي": "ImapLibrary2.imap_proxy.IMAP4SSLProxy",
    "يماب_ليبراري_2_يماب_بروكسي_IMAP_4_SSL_بروكسي_افتح": "ImapLibrary2.imap_proxy.IMAP4SSLProxy.open",
    "يماب_ليبراري_2_يماب_بروكسي_IMAP_4_بروكسي": "ImapLibrary2.imap_proxy.IMAP4Proxy",
    "يماب_ليبراري_2_يماب_ليبراري_2": "ImapLibrary2.ImapLibrary2",
    "يماب_ليبراري_2_يماب_ليبراري_2_أغلق_ميلبوكس": "ImapLibrary2.ImapLibrary2.close_mailbox",
    "يماب_ليبراري_2_يماب_ليبراري_2_احذف_كل_يميلس": "ImapLibrary2.ImapLibrary2.delete_all_emails",
    "يماب_ليبراري_2_يماب_ليبراري_2_احذف_يميل": "ImapLibrary2.ImapLibrary2.delete_email",
    "يماب_ليبراري_2_يماب_ليبراري_2_افتح_لينك_فروم_ميل": "ImapLibrary2.ImapLibrary2.open_link_from_mail",
    "يماب_ليبراري_2_يماب_ليبراري_2_افتح_لينك_فروم_يميل": "ImapLibrary2.ImapLibrary2.open_link_from_email",
    "يماب_ليبراري_2_يماب_ليبراري_2_افتح_ميلبوكس": "ImapLibrary2.ImapLibrary2.open_mailbox",
    "يماب_ليبراري_2_يماب_ليبراري_2_افتح_ميلبوكس_وث": "ImapLibrary2.ImapLibrary2.open_mailbox_oauth",
    "يماب_ليبراري_2_يماب_ليبراري_2_انتظار_فور_ميل": "ImapLibrary2.ImapLibrary2.wait_for_mail",
    "يماب_ليبراري_2_يماب_ليبراري_2_انتظار_فور_يميل": "ImapLibrary2.ImapLibrary2.wait_for_email",
    "يماب_ليبراري_2_يماب_ليبراري_2_جلب_اتاتشمينتس_فروم_يميل": "ImapLibrary2.ImapLibrary2.get_attachments_from_email",
    "يماب_ليبراري_2_يماب_ليبراري_2_جلب_لينكس_فروم_يميل": "ImapLibrary2.ImapLibrary2.get_links_from_email",
    "يماب_ليبراري_2_يماب_ليبراري_2_جلب_مطابقات_فروم_يميل": "ImapLibrary2.ImapLibrary2.get_matches_from_email",
    "يماب_ليبراري_2_يماب_ليبراري_2_جلب_مولتيبارت_بارام": "ImapLibrary2.ImapLibrary2.get_multipart_param",
    "يماب_ليبراري_2_يماب_ليبراري_2_جلب_مولتيبارت_بيلود": "ImapLibrary2.ImapLibrary2.get_multipart_payload",
    "يماب_ليبراري_2_يماب_ليبراري_2_جلب_مولتيبارت_فيلد": "ImapLibrary2.ImapLibrary2.get_multipart_field",
    "يماب_ليبراري_2_يماب_ليبراري_2_جلب_مولتيبارت_فيلد_ناميس": "ImapLibrary2.ImapLibrary2.get_multipart_field_names",
    "يماب_ليبراري_2_يماب_ليبراري_2_جلب_مولتيبارت_كونتينت_نوع": "ImapLibrary2.ImapLibrary2.get_multipart_content_type",
    "يماب_ليبراري_2_يماب_ليبراري_2_جلب_يميل_بودي": "ImapLibrary2.ImapLibrary2.get_email_body",
    "يماب_ليبراري_2_يماب_ليبراري_2_جلب_يميل_عدد": "ImapLibrary2.ImapLibrary2.get_email_count",
    "يماب_ليبراري_2_يماب_ليبراري_2_مارك_اس_اقرأ": "ImapLibrary2.ImapLibrary2.mark_as_read",
    "يماب_ليبراري_2_يماب_ليبراري_2_مارك_كل_يميلس_اس_اقرأ": "ImapLibrary2.ImapLibrary2.mark_all_emails_as_read",
    "يماب_ليبراري_2_يماب_ليبراري_2_مارك_يميل_اس_اقرأ": "ImapLibrary2.ImapLibrary2.mark_email_as_read",
    "يماب_ليبراري_2_يماب_ليبراري_2_والك_مولتيبارت_يميل": "ImapLibrary2.ImapLibrary2.walk_multipart_email",
}

ROBOTFRAMEWORK_IMAPLIBRARY2_CONSTS = {
    "يماب_ليبراري_2_فيرسيون_فيرسيون": "ImapLibrary2.version.VERSION",
    "يماب_ليبراري_2_يماب_بروكسي_IMAP4_PORT": "ImapLibrary2.imap_proxy.IMAP4_PORT",
    "يماب_ليبراري_2_يماب_بروكسي_IMAP4_SSL_PORT": "ImapLibrary2.imap_proxy.IMAP4_SSL_PORT",
    "يماب_ليبراري_2_يماب_بروكسي_PROXY_TYPE_HTTP": "ImapLibrary2.imap_proxy.PROXY_TYPE_HTTP",
    "يماب_ليبراري_2_يماب_بروكسي_PROXY_TYPE_سوكس4": "ImapLibrary2.imap_proxy.PROXY_TYPE_SOCKS4",
    "يماب_ليبراري_2_يماب_بروكسي_PROXY_TYPE_سوكس5": "ImapLibrary2.imap_proxy.PROXY_TYPE_SOCKS5",
    "يماب_ليبراري_2_يماب_ليبراري_2_PORT": "ImapLibrary2.ImapLibrary2.PORT",
    "يماب_ليبراري_2_يماب_ليبراري_2_PORT_سيكور": "ImapLibrary2.ImapLibrary2.PORT_SECURE",
    "يماب_ليبراري_2_يماب_ليبراري_2_ROBOT_ليبراري_SCOPE": "ImapLibrary2.ImapLibrary2.ROBOT_LIBRARY_SCOPE",
    "يماب_ليبراري_2_يماب_ليبراري_2_ROBOT_ليبراري_فيرسيون": "ImapLibrary2.ImapLibrary2.ROBOT_LIBRARY_VERSION",
    "يماب_ليبراري_2_يماب_ليبراري_2_فولدير": "ImapLibrary2.ImapLibrary2.FOLDER",
}

IMPORT_MODULES = ['ImapLibrary2', 'ImapLibrary2.imap_proxy', 'ImapLibrary2.version']
IMPORT_CHECK = r"(?<![\w.])(?:ImapLibrary2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROBOTFRAMEWORK_IMAPLIBRARY2_HELP = [
    "# robotframework_imaplibrary2 - مكتبة ImapLibrary2 للغة APL",
]

_ROBOTFRAMEWORK_IMAPLIBRARY2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _robotframework_imaplibrary2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROBOTFRAMEWORK_IMAPLIBRARY2_CONSTS:
        return ROBOTFRAMEWORK_IMAPLIBRARY2_CONSTS[word]
    if word in ROBOTFRAMEWORK_IMAPLIBRARY2_FUNCS:
        return ROBOTFRAMEWORK_IMAPLIBRARY2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROBOTFRAMEWORK_IMAPLIBRARY2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROBOTFRAMEWORK_IMAPLIBRARY2_TOKEN.sub(_robotframework_imaplibrary2_replace, text)
