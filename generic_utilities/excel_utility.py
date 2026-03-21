import xlrd

path = r'C:\Users\Ramya\PycharmProjects\POM-M5-Feb28-Weekend\external_files\demowebshop_testdata.xlsx'


def read_testdata():
    workbook = xlrd.open_workbook(path)                 ## book object
    worksheet = workbook.sheet_by_name("Sheet1")        ## sheet object
    rows = worksheet.get_rows()                         ## generator object
    header = next(rows)

    d = {}
    for row in rows:
        d[row[0].value] = row[1].value

    return d
data = read_testdata()
print(data)






































































