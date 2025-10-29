from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup

# 设置 WebDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# 打开目标网页
url = "https://www.chinamoney.com.cn/english/bdInfo/"
driver.get(url)

# 等待页面加载完成
driver.implicitly_wait(10)  # 等待最多 10 秒，直到页面加载完成

# 获取网页内容
html = driver.page_source

# 使用 BeautifulSoup 解析网页
soup = BeautifulSoup(html, 'html.parser')

# 查找表格
table = soup.find('table', class_='bd-table')

# 检查表格是否找到
if not table:
    print("没有找到表格")
else:
    # 提取表格行数据
    rows = []
    for row in table.find_all('tr')[1:]:  # 跳过表头
        cells = row.find_all('td')
        if len(cells) == 6:
            isin = cells[0].text.strip()
            bond_code = cells[1].text.strip()
            issuer = cells[2].text.strip()
            bond_type = cells[3].text.strip()
            issue_date = cells[4].text.strip()
            latest_rating = cells[5].text.strip()
            # 过滤符合条件的行
            if bond_type == "Treasury Bond" and "2023" in issue_date:
                rows.append({
                    'ISIN': isin,
                    'Bond Code': bond_code,
                    'Issuer': issuer,
                    'Bond Type': bond_type,
                    'Issue Date': issue_date,
                    'Latest Rating': latest_rating
                })

    # 保存数据到 CSV 文件
    if rows:
        with open('treasury_bonds_2023.csv', mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=['ISIN', 'Bond Code', 'Issuer', 'Bond Type', 'Issue Date', 'Latest Rating'])
            writer.writeheader()
            writer.writerows(rows)

        print(f"已写入 {len(rows)} 条记录到 treasury_bonds_2023.csv")
    else:
        print("没有符合条件的数据")

# 关闭浏览器
driver.quit()
