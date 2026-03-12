import sys
import transform_module as transform
import logging

logging.basicConfig(level = logging.INFO, format = '%(levelname)s: %(message)s')

if __name__ == "__main__":
    if len(sys.argv) != 4:
        logging.error("Usage: python script.py <input_file_path> <output_file_path>")
        sys.exit(1)

    input_file_path = sys.argv[1]
    output_dim_file_path = sys.argv[2]
    output_tmp_file_path = sys.argv[3]

    regions_id_map = {
        "Hlavní město Praha": 1,
        "Středočeský kraj": 2,
        "Jihočeský kraj": 3,
        "Plzeňský kraj": 4,
        "Karlovarský kraj": 5,
        "Ústecký kraj": 6,
        "Liberecký kraj": 7,
        "Královéhradecký kraj": 8,
        "Pardubický kraj": 9,
        "Kraj Vysočina": 10,
        "Jihomoravský kraj": 11,
        "Olomoucký kraj": 12,
        "Moravskoslezský kraj": 13,
        "Zlínský kraj": 14
    }

    try:
        # Joint transforms
        df = transform.load_csv_to_dataframe(input_file_path)
        df = transform.select_rows(df, 'uzemi_cis', 100)
        # I am explicitly working just with these names
        df = transform.rename_columns(df, {'stapro_txt': 'stapro', 'cznace_txt': 'cznace', 'rok': 'year', 'hodnota': 'waste_amount'})
        df = transform.add_surrogate_key(df, ['stapro', 'cznace'], 'cate_id')

        # dim_waste_category.csv
        df_dim = df.copy()
        df_dim = transform.project_columns(df_dim, ['cate_id', 'stapro', 'cznace'])
        df_dim = transform.deduplicate(df_dim, ['cate_id'])
        transform.save_dataframe_to_csv(df_dim, output_dim_file_path)

        # tmp_waste.csv
        df_tmp = df.copy()
        df_tmp = transform.rename_columns(df_tmp, {'cate_id': 'cate_ref'})
        df_tmp = transform.add_foreign_key(df_tmp, 'uzemi_txt', regions_id_map, 'region_ref')
        df_tmp = transform.project_columns(df_tmp, ['region_ref', 'year', 'cate_ref', 'waste_amount'])
        df_tmp = transform.remove_na(df_tmp, ['waste_amount'])
        df_tmp = transform.to_integer(df_tmp, 'waste_amount')
        transform.save_dataframe_to_csv(df_tmp, output_tmp_file_path)

        
    except Exception as e:
        logging.error(f"Failed to process the data: {e}")
