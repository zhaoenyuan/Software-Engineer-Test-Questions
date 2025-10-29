import re

def reg_search(text, regex_list):
    result = []
    

    for regex_dict in regex_list:
        match_dict = {}

        for field, regex in regex_dict.items():
            
            matches = re.findall(regex, text)
            if matches:
                # 如果有匹配结果，根据需要处理为单个值或列表
                if field == '换股期限':
                    # 对于换股期限的匹配，处理成日期格式 yyyy-mm-dd
                    formatted_dates = [f'{year}-{month.zfill(2)}-{day.zfill(2)}' for year, month, day in matches]
                    match_dict[field] = formatted_dates
                else:
                    # 对于其他字段，如果有多个匹配项，存储列表，单个匹配项存储单一值
                    match_dict[field] = matches[0] if len(matches) == 1 else matches
            else:
                # 如果没有匹配结果，保存为空列表
                match_dict[field] = []
        
        
        result.append(match_dict)
    
    return result

# 测试数据
text = '''标的证券：本期发行的证券为可交换为发行人所持中国长江电力股份
有限公司股票（股票代码：600900.SH，股票简称：长江电力）的可交换公司债
券。
换股期限：本期可交换公司债券换股期限自可交换公司债券发行结束
之日满 12 个月后的第一个交易日起至可交换债券到期日止，即 2023 年 6 月 2
日至 2027 年 6 月 1 日止。'''

regex_list = [{
    '标的证券': r'(\d{6}\.SH)',  # 匹配股票代码，类似 "600900.SH"
    '换股期限': r'(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日'  # 匹配换股期限日期，允许空格
}]


# 调用函数
results = reg_search(text, regex_list)
print(results)
