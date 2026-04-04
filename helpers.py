import pandas as pd
import os
import glob



class Help:
    def __init__(self, file_path, working_dir=None):
        self.file_path = file_path
        self.working_dir = working_dir
  
        self.find_files()
        df_sensors_list = [self.read_sensor_files(f) for f in self.train_files]
        df_RUL_list = [pd.read_csv(f, names=['RUL']) for f in self.RUL_Files]

        self.df_sensors = pd.concat(df_sensors_list)
        self.df_RUL= pd.concat(df_RUL_list)

    def find_files(self):
        if not self.working_dir == None:
            os.chdir(self.working_dir)

        self.train_files = glob.glob(f'{self.file_path}/train*.txt')
        self.train_files.sort()
        self.RUL_Files = glob.glob(f'{self.file_path}/RUL*.txt')
        self.RUL_Files.sort()

    def read_sensor_files(self, file_name):
        index_names = ['unit_number', 'time_in_cycles']
        setting_names = ['setting_1', 'setting_2', 'setting_3']
        sensor_names = ['s_{}'.format(i) for i in range(1, 22)]
        col_names = index_names + setting_names + sensor_names


        return pd.read_csv(file_name, header= None, names=col_names, sep='\s+')

    def return_data(self, return_relu= False):
        if return_relu:
            return self.df_sensors, self.df_RUL
        else:
            return self.df_sensors