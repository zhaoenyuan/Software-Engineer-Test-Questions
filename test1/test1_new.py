
# https://www.chinamoney.com.cn/ags/ms/cm-u-bond-md/BondMarketInfoListEN
import requests
import csv

api_url = "https://www.chinamoney.com.cn/ags/ms/cm-u-bond-md/BondMarketInfoListEN"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36"
}

params = {
    "pageNo": 1,
    "pageSize": 15,
    "isin": "",
    "bondCode": "",
    "issueEnty": "",
    "bondType": "100001", 
    "couponType": "",
    "issueYear": 2023,
    "rtngShrt": "",
    "bondSpclPrjctVrty": ""
}
for i in range(1, 9):
    # 发送请求获取数据
    params["pageNo"] = i
    response = requests.post(api_url, headers=HEADERS, params=params)

    # 检查响应状态码
    if response.status_code == 200:
        try:
            # 尝试解析 JSON 数据
            data = response.json()
            print("成功解析 JSON 数据")
        except ValueError as e:
            print("无法解析 JSON，响应内容如下：")
            print(response.text) 
    else:
        print("请求失败，状态码：", response.status_code)
        exit()  

    # 检查返回的数据结构是否正确
    if 'data' in data and 'resultList' in data['data']:
        # 提取债券数据
        rows = []
        for item in data['data']['resultList']:
            # 如果是Treasury Bond并且是2023年发布的，加入列表
            if item.get("bondType") == "Treasury Bond" and "2023" in item.get("issueStartDate", ""):
                rows.append({
                    "ISIN": item.get("isin", ""),
                    "Bond Code": item.get("bondCode", ""),
                    "Issuer": item.get("entyFullName", ""),
                    "Bond Type": item.get("bondType", ""),
                    "Issue Date": item.get("issueStartDate", ""),
                    "Latest Rating": item.get("debtRtng", "N/A")  
                })
    else:
        print("没有符合条件的数据")
        exit()

    # 保存数据到 CSV 文件
    if rows:
        with open('treasury_bonds_2023.csv', mode='a', newline='', encoding='utf-8') as file:
            fieldnames = ["ISIN", "Bond Code", "Issuer", "Bond Type", "Issue Date", "Latest Rating"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            if i == 1:
                writer.writeheader()  # 写入表头
            writer.writerows(rows)  # 写入数据行

        print(f"已写入 {len(rows)} 条记录到 treasury_bonds_2023.csv")
    else:
        print("没有符合条件的数据")

