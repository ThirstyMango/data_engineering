import pandas as pd
import os.path
import logging
import sys

logging.basicConfig(level = logging.INFO, format = '%(levelname)s: %(message)s')

def load_csv(file_name: str) -> pd.DataFrame:

    if not os.path.isfile(file_name):
        logging.error(f'The file {file_name} does not exist.')
        raise

    try:
        data = pd.read_csv(file_name)
        return data

    except Exception as e:
        logging.error(f'An unknown error has occurred while trying to read the file {e}.')
        raise

def transform_data(data: pd.DataFrame, cols_i: list[int], cols_names: list[str], numeric_cols_i: list[int], ) -> pd.DataFrame:
    data = to_numeric(data, numeric_cols_i)
    data = project_cols(data, cols_i, cols_names)
    return data

def project_cols(data: pd.DataFrame, cols_i: list[int], cols_names: list[str]) -> pd.DataFrame:
    df = data.iloc[:, cols_i]
    df.columns = cols_names
    return df

def to_numeric(data: pd.DataFrame, cols_i: list[int]) -> pd.DataFrame:
    for col_i in cols_i:
        data.iloc[:, col_i] = data.iloc[:, col_i].astype(str).str.replace('\xa0', '').str.replace(',', '.').pipe(pd.to_numeric, errors = 'coerce')
        pass
    return data

def save_csv(data: pd.DataFrame, file_name: str, index_label: str, index_start: int) -> None:
    try:
        data.index += index_start
        data.to_csv(file_name, index_label = index_label)

    except Exception as e:
        logging.error(f'An error occured while loading the file: {e}')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        logging.error('Usage: python extract_json.py <file/path> <indexes of columns>')

    file_name = sys.argv[1]
    # Indexes of columns to be projected
    cols_i = [int(num) for num in sys.argv[2:]]

    try:
        data = load_csv(file_name)
        data = transform_data(data, cols_i, ['region_name', 'region_size'], [cols_i[1]])
        save_csv(data, file_name = 'dim_regions.csv', index_label = 'region_id', index_start = 1)

        logging.info(f'Successfully saved the data to {file_name}.')

    except Exception as e:
        logging.error(f'Failed to load the file from {file_name}: {e}')

