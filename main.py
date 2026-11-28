import requests
import os
from datetime import datetime, timezone, timedelta

# 多账号配置，使用英文逗号分隔
emails = os.environ.get('EMAIL', '').split(',')
passwords = os.environ.get('PASSWD', '').split(',')

# Telegram 配置
TG_BOT_TOKEN = os.environ.get('TG_BOT_TOKEN', '')
TG_CHAT_ID = os.environ.get('TG_CHAT_ID', '')

# 签到网站
BASE_URL = 'https://ikuuu.one'
login_url = BASE_URL + '/auth/login'
check_url = BASE_URL + '/user/checkin'

header = {
    'origin': BASE_URL,
    'user-agent': (
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
        'AppleWebKit/537.36 (KHTML, like Gecko) '
        'Chrome/109.0.0.0 Safari/537.36'
    )
}


# Telegram 消息推送
def push(content):
    if not TG_BOT_TOKEN or not TG_CHAT_ID:
        print('未配置 Telegram 推送参数')
        return

    url = f'https://api.telegram.org/bot{TG_BOT_TOKEN}/sendMessage'

    data = {
        'chat_id': TG_CHAT_ID,
        'text': content
    }

    try:
        resp = requests.post(url, json=data, timeout=20)
        if resp.ok and resp.json().get('ok'):
            print('Telegram 推送成功')
        else:
            print('Telegram 推送失败')
    except requests.RequestException:
        print('Telegram 推送网络异常')


# 北京时间
now = datetime.now(
    timezone(timedelta(hours=8))
).strftime('%Y-%m-%d %H:%M:%S')

# 检查账号配置
if len(emails) != len(passwords) or not all(emails) or not all(passwords):
    raise SystemExit('EMAIL 和 PASSWD 配置错误')

results = []
success = 0
failed = 0

# 多账号签到
for index, (email, passwd) in enumerate(
    zip(emails, passwords), start=1
):
    session = requests.Session()

    data = {
        'email': email.strip(),
        'passwd': passwd.strip()
    }

    try:
        print(f'账号 {index} 开始登录...')

        response = session.post(
            url=login_url,
            headers=header,
            data=data,
            timeout=30
        )
        response.raise_for_status()
        login_result = response.json()

        print(login_result.get('msg', '未知登录结果'))

        if str(login_result.get('ret')) != '1':
            raise ValueError('登录失败')

        response = session.post(
            url=check_url,
            headers=header,
            timeout=30
        )
        response.raise_for_status()
        result = response.json()

        msg = result.get('msg', '未知签到结果')
        print(msg)

        if str(result.get('ret')) == '1':
            success += 1
            results.append(
                f'✅ 账号 {index}\n{email}\n{msg}'
            )
        else:
            failed += 1
            results.append(
                f'⚠️ 账号 {index}\n{email}\n{msg}'
            )

    except Exception:
        failed += 1
        results.append(
            f'❌ 账号 {index}\n{email}\n签到或登录异常'
        )

    finally:
        session.close()

# 汇总 Telegram 消息
content = (
    '🚀 iKuuu 自动签到\n'
    '━━━━━━━━━━━━━━\n'
    f'📅 时间：{now}\n'
    f'👤 账号数量：{len(emails)}\n'
    f'✅ 成功：{success}\n'
    f'❌ 未成功：{failed}\n'
    '━━━━━━━━━━━━━━\n\n'
    + '\n\n'.join(results)
    + '\n\n━━━━━━━━━━━━━━\n'
    '🤖 GitHub Actions 自动执行'
)

push(content)
