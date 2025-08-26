# Safe-Bruteforce

一个 **本地弱口令爆破练习工具**，基于 Python 编写。   

## 功能
- 从字典文件读取密码进行尝试  
- 从 JSON / CSV 文件加载用户数据库  
- 支持延迟控制，避免爆破过快  
- 可选择找到正确密码后继续爆破  
- 可将尝试结果写入日志文件  
- 可开启详细模式，显示每一次尝试  

## 使用方法

### 1. 准备用户数据库

**JSON 格式 (users.json)：**
```json
{
  "admin": "123456",
  "test": "password",
  "user": "qwerty"
}
```

**CSV 格式 (users.csv)：**

```
username,password
admin,123456
test,password
user,qwerty
```

### 2. 准备密码字典

新建 `pass.txt`：

```
111111
123456
password
admin123
qwerty
```

### 3. 命令行参数说明

```
-u, --username   指定用户名
-w, --wordlist   密码字典文件路径
-db, --database  用户数据库文件 (支持 JSON / CSV)
-d, --delay      尝试间隔秒数 (默认 0.5s)
-v, --verbose    显示详细信息 (打印每一次尝试)
-o, --output     保存日志到指定文件
-c, --continue   找到密码后仍然继续爆破
```

### 4. 示例

爆破用户 `admin`：

```
python safe_bruteforce.py -u admin -w pass.txt -db users.json
```

显示详细信息，并保存日志：

```
python safe_bruteforce.py -u test -w pass.txt -db users.csv -v -o result.log
```

找到密码后继续尝试：

```
python safe_bruteforce.py -u user -w pass.txt -db users.json -c
```

### 5. 输出示例

```
[+] 开始爆破用户 admin...
[*] 尝试密码: 111111
[*] 尝试密码: 123456
[SUCCESS] 用户 admin 的密码是: 123456
```