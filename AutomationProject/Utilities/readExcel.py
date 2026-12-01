import openpyxl
import os


class ReadExcel:

    @staticmethod
    def get_test_data(sheet_name):

        file_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "Testdata",
            "testdata.xlsx"
        )

        workbook = openpyxl.load_workbook(file_path)

        sheet = workbook[sheet_name]

        headers = [
            cell.value for cell in sheet[1]
        ]

        test_data = []

        for row in sheet.iter_rows(min_row=2, values_only=True):

            if all(value is None for value in row):
                continue

            data = dict(zip(headers, row))

            test_data.append(data)

        workbook.close()

        return test_data