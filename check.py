from db import get_db_connection

conn = get_db_connection()
# 文字化け行を削除
conn.execute("DELETE FROM ingredients WHERE name = '????'")
conn.commit()
conn.close()

print("文字化けデータを削除しました。")