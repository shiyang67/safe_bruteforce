# safe_bruteforce.py

import argparse
import time
import json
import csv
import os

def load_user_db(db_path):
    """加载用户数据库（支持 JSON / CSV）"""
    if not os.path.exists(db_path):
        raise FileNotFoundError(f"用户数据库文件不存在: {db_path}")
    
    ext = os.path.splitext(db_path)[1].lower()
    user_db = {}

    if ext == ".json":
        with open(db_path, "r", encoding="utf-8") as f:
            user_db = json.load(f)
    elif ext == ".csv":
        with open(db_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                user_db[row["username"]] = row["password"]
    else:
        raise ValueError("仅支持 JSON 或 CSV 格式的用户数据库")

    return user_db

def try_login(username, password, user_db):
    """模拟登录验证"""
    real_pass = user_db.get(username)
    return real_pass == password

def bruteforce(username, wordlist, user_db, delay=0.5, verbose=False, logfile=None, stop_first=True):
    """简单爆破逻辑"""
    log = []
    print(f"[+] 开始爆破用户 {username}...")

    for pwd in wordlist:
        pwd = pwd.strip()
        msg = f"[*] 尝试密码: {pwd}"
        if verbose:
            print(msg)
        log.append(msg)

        if try_login(username, pwd, user_db):
            success_msg = f"[SUCCESS] 用户 {username} 的密码是: {pwd}"
            print(success_msg)
            log.append(success_msg)

            if logfile:
                with open(logfile, "a", encoding="utf-8") as f:
                    f.write("\n".join(log) + "\n")
            if stop_first:
                return pwd
        time.sleep(delay)

    fail_msg = "[-] 未找到正确密码"
    print(fail_msg)
    log.append(fail_msg)

    if logfile:
        with open(logfile, "a", encoding="utf-8") as f:
            f.write("\n".join(log) + "\n")
    return None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="本地弱口令爆破练习工具")
    parser.add_argument("-u", "--username", required=True, help="用户名")
    parser.add_argument("-w", "--wordlist", required=True, help="密码字典文件路径")
    parser.add_argument("-db", "--database", required=True, help="用户数据库文件路径 (支持 JSON / CSV)")
    parser.add_argument("-d", "--delay", type=float, default=0.5, help="尝试间隔秒数 (默认 0.5s)")
    parser.add_argument("-v", "--verbose", action="store_true", help="显示每次尝试的密码")
    parser.add_argument("-o", "--output", help="保存日志到文件")
    parser.add_argument("-c", "--continue", dest="cont", action="store_true", help="找到密码后继续爆破")
    args = parser.parse_args()

    user_db = load_user_db(args.database)

    with open(args.wordlist, "r", encoding="utf-8") as f:
        passwords = f.readlines()

    bruteforce(
        args.username,
        passwords,
        user_db,
        delay=args.delay,
        verbose=args.verbose,
        logfile=args.output,
        stop_first=not args.cont
    )
