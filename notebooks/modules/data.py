import zipfile
import pandas as pd
import os

'''
'''

class InsuranceData:
    """
    """
    def get_data(self):
        atual_path = os.path.abspath(os.getcwd())
        raw_data_path = os.path.join(os.path.dirname(atual_path),'data/raw/')
        file_zip = 'porto-seguro-safe-driver-prediction.zip'
        with zipfile.ZipFile(raw_data_path+file_zip, 'r') as zip_ref:
            with zip_ref.open('train.csv') as csvfile:
                df_insurance = pd.read_csv(csvfile)

        return df_insurance
