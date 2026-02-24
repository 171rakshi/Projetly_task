from xlrd import*

def read_locators(projectly_locators,datas):
    workbook=open_workbook(projectly_locators)
    sheet=workbook.sheet_by_name(datas)
    count=sheet.nrows
    d={}
    for i in range(1,count):
        data=sheet.row_values(i)
        d[data[0]] = [data[1],data[2]]
    return d