import os
import pymysql
from dotenv import load_dotenv

load_dotenv()

# 使用 root 密碼或 dev_user 登入建立測試庫
# 提示：若 dev_user 權限不足，可暫時將 user 改為 'root' 並填入 root 密碼
root_password = input("請輸入 MySQL root 密碼: ")

conn = pymysql.connect(
    host=os.getenv('DB_HOST', 'localhost'),
    port=int(os.getenv('DB_PORT', 3306)),
    user='root',
    password=root_password,
    charset='utf8mb4'
)

with conn.cursor() as cursor:
    print("1. 建立 train_test_db 資料庫...")
    cursor.execute("""
        CREATE DATABASE IF NOT EXISTS train_test_db
        DEFAULT CHARACTER SET utf8mb4
        DEFAULT COLLATE utf8mb4_unicode_ci;
    """)
    cursor.execute("GRANT ALL PRIVILEGES ON train_test_db.* TO 'dev_user'@'localhost';")
    cursor.execute("FLUSH PRIVILEGES;")
    
    print("2. 建立 projects 資料表結構...")
    cursor.execute("USE train_test_db;")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(80) NOT NULL,
            description VARCHAR(500),
            tech_stack VARCHAR(100),
            status VARCHAR(20) NOT NULL,
            link_url VARCHAR(255),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
    """)

conn.commit()
conn.close()
print("🎉 train_test_db 與 projects 資料表已順利建立完成！")