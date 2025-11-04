import pickle
import os

class SaveLoadSystem:
    def __init__(self, file_extension, save_folder):
        self.file_extension = file_extension
        self.save_folder = save_folder

    def _path(self, name): #builds file path
        os.makedirs(self.save_folder, exist_ok=True)
        return os.path.join(self.save_folder, name + self.file_extension)

    def save_data(self, data, name):
        with open(self._path(name), "wb") as f:
            pickle.dump(data, f)

    def load_data(self, name):
        with open(self._path(name), "rb") as f:
            return pickle.load(f)

    def check_for_file(self, name):
        return os.path.exists(self._path(name))

    def load_game_data(self, files_to_load, default_data):
        variables = []
        for index, file in enumerate(files_to_load):
            if self.check_for_file(file):
                variables.append(self.load_data(file))
            else:
                variables.append(default_data[index])
        return tuple(variables) if len(variables) > 1 else variables[0]

    def save_game_data(self, data_to_save, file_names):
        for index, file in enumerate(data_to_save):
            self.save_data(file, file_names[index])
