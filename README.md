Last updated: 2026-12-08

# مكتبة robotframework_imaplibrary2 للغة APL

مكتبة ImapLibrary2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ImapLibrary2`.

## التثبيت

```
عمار مكتبة تحميل robotframework_imaplibrary2
```

أو من داخل مشروعك:

```apl
استورد ImapLibrary2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ImapLibrary2`، فلازم تكون متسطبة:

```
pip install robotframework-imaplibrary2
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 28، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يماب_ليبراري_2_فيرسيون_جلب_فيرسيون` | `ImapLibrary2.version.get_version` | دالة |
| `يماب_ليبراري_2_يماب_بروكسي_IMAP_4_SSL_بروكسي` | `ImapLibrary2.imap_proxy.IMAP4SSLProxy` | دالة |
| `يماب_ليبراري_2_يماب_بروكسي_IMAP_4_SSL_بروكسي_افتح` | `ImapLibrary2.imap_proxy.IMAP4SSLProxy.open` | دالة |
| `يماب_ليبراري_2_يماب_بروكسي_IMAP_4_بروكسي` | `ImapLibrary2.imap_proxy.IMAP4Proxy` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2` | `ImapLibrary2.ImapLibrary2` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_أغلق_ميلبوكس` | `ImapLibrary2.ImapLibrary2.close_mailbox` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_احذف_كل_يميلس` | `ImapLibrary2.ImapLibrary2.delete_all_emails` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_احذف_يميل` | `ImapLibrary2.ImapLibrary2.delete_email` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_افتح_لينك_فروم_ميل` | `ImapLibrary2.ImapLibrary2.open_link_from_mail` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_افتح_لينك_فروم_يميل` | `ImapLibrary2.ImapLibrary2.open_link_from_email` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_افتح_ميلبوكس` | `ImapLibrary2.ImapLibrary2.open_mailbox` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_افتح_ميلبوكس_وث` | `ImapLibrary2.ImapLibrary2.open_mailbox_oauth` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_انتظار_فور_ميل` | `ImapLibrary2.ImapLibrary2.wait_for_mail` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_انتظار_فور_يميل` | `ImapLibrary2.ImapLibrary2.wait_for_email` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_جلب_اتاتشمينتس_فروم_يميل` | `ImapLibrary2.ImapLibrary2.get_attachments_from_email` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_جلب_لينكس_فروم_يميل` | `ImapLibrary2.ImapLibrary2.get_links_from_email` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_جلب_مطابقات_فروم_يميل` | `ImapLibrary2.ImapLibrary2.get_matches_from_email` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_جلب_مولتيبارت_بارام` | `ImapLibrary2.ImapLibrary2.get_multipart_param` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_جلب_مولتيبارت_بيلود` | `ImapLibrary2.ImapLibrary2.get_multipart_payload` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_جلب_مولتيبارت_فيلد` | `ImapLibrary2.ImapLibrary2.get_multipart_field` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_جلب_مولتيبارت_فيلد_ناميس` | `ImapLibrary2.ImapLibrary2.get_multipart_field_names` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_جلب_مولتيبارت_كونتينت_نوع` | `ImapLibrary2.ImapLibrary2.get_multipart_content_type` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_جلب_يميل_بودي` | `ImapLibrary2.ImapLibrary2.get_email_body` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_جلب_يميل_عدد` | `ImapLibrary2.ImapLibrary2.get_email_count` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_مارك_اس_اقرأ` | `ImapLibrary2.ImapLibrary2.mark_as_read` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_مارك_كل_يميلس_اس_اقرأ` | `ImapLibrary2.ImapLibrary2.mark_all_emails_as_read` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_مارك_يميل_اس_اقرأ` | `ImapLibrary2.ImapLibrary2.mark_email_as_read` | دالة |
| `يماب_ليبراري_2_يماب_ليبراري_2_والك_مولتيبارت_يميل` | `ImapLibrary2.ImapLibrary2.walk_multipart_email` | دالة |
| `يماب_ليبراري_2_فيرسيون_فيرسيون` | `ImapLibrary2.version.VERSION` | ثابت |
| `يماب_ليبراري_2_يماب_بروكسي_IMAP4_PORT` | `ImapLibrary2.imap_proxy.IMAP4_PORT` | ثابت |
| `يماب_ليبراري_2_يماب_بروكسي_IMAP4_SSL_PORT` | `ImapLibrary2.imap_proxy.IMAP4_SSL_PORT` | ثابت |
| `يماب_ليبراري_2_يماب_بروكسي_PROXY_TYPE_HTTP` | `ImapLibrary2.imap_proxy.PROXY_TYPE_HTTP` | ثابت |
| `يماب_ليبراري_2_يماب_بروكسي_PROXY_TYPE_سوكس4` | `ImapLibrary2.imap_proxy.PROXY_TYPE_SOCKS4` | ثابت |
| `يماب_ليبراري_2_يماب_بروكسي_PROXY_TYPE_سوكس5` | `ImapLibrary2.imap_proxy.PROXY_TYPE_SOCKS5` | ثابت |
| `يماب_ليبراري_2_يماب_ليبراري_2_PORT` | `ImapLibrary2.ImapLibrary2.PORT` | ثابت |
| `يماب_ليبراري_2_يماب_ليبراري_2_PORT_سيكور` | `ImapLibrary2.ImapLibrary2.PORT_SECURE` | ثابت |
| `يماب_ليبراري_2_يماب_ليبراري_2_ROBOT_ليبراري_SCOPE` | `ImapLibrary2.ImapLibrary2.ROBOT_LIBRARY_SCOPE` | ثابت |
| `يماب_ليبراري_2_يماب_ليبراري_2_ROBOT_ليبراري_فيرسيون` | `ImapLibrary2.ImapLibrary2.ROBOT_LIBRARY_VERSION` | ثابت |
| `يماب_ليبراري_2_يماب_ليبراري_2_فولدير` | `ImapLibrary2.ImapLibrary2.FOLDER` | ثابت |
