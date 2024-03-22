class DimRegionsQueries:
    """
    Contains SQL queries related to the dim_regions table.
    """

    drop_table_query = """
    DROP TABLE IF EXISTS dim_regions;
    """

    create_table_query = """
    CREATE TABLE dim_regions (
        region_id INTEGER,
        region_name VARCHAR(255),
        region_area FLOAT
    );
    """
    
    insert_query = """
    INSERT INTO dim_regions (region_id, region_name, region_area)
    VALUES %s;
    """

    alter_table_query = """
    ALTER TABLE dim_regions
    ADD CONSTRAINT dim_regions_pk PRIMARY KEY (region_id);
    """


class DimYearsQueries:
    """
    Contains SQL queries related to the dim_years table.
    """

    drop_table_query = """
    DROP TABLE IF EXISTS dim_years;
    """

    create_table_query = """
    CREATE TABLE dim_years (
        year INTEGER
    );
    """

    alter_table_query = """
    ALTER TABLE dim_years
    ADD CONSTRAINT dim_years_pk PRIMARY KEY (year);
    """


class DimWasteCategoryQueries:
    """
    Contains SQL queries related to the dim_waste_category table.
    """

    drop_table_query = """
    DROP TABLE IF EXISTS dim_waste_category;
    """

    create_table_query = """
    CREATE TABLE dim_waste_category (
        cate_id INTEGER,
        stapro VARCHAR(255),
        cznace VARCHAR(255)
    );
    """

    alter_table_query = """
    ALTER TABLE dim_waste_category
    ADD CONSTRAINT dim_waste_category_pk PRIMARY KEY (cate_id);
    """


class DimExpensesCategoryQueries:
    """
    Contains SQL queries related to the dim_expenses_category table.
    """

    drop_table_query = """
    DROP TABLE IF EXISTS dim_expenses_category;
    """

    create_table_query = """
    CREATE TABLE dim_expenses_category (
        cate_id INTEGER,
        ukazatel VARCHAR(255),
        ozp VARCHAR(255)
    )
    """

    alter_table_query = """
    ALTER TABLE dim_expenses_category
    ADD CONSTRAINT dim_expenses_category_pk PRIMARY KEY (cate_id);
    """


class FactWastePopulationQueries:
    """
    Contains SQL queries related to the fact_waste table.
    """

    drop_table_query = """
    DROP TABLE IF EXISTS fact_waste;
    """

    create_table_query = """
    CREATE TABLE fact_waste (
        region_ref INTEGER,
        year INTEGER,
        cate_ref INTEGER,
        population FLOAT,
        waste_amount FLOAT,
        waste_per_capita FLOAT
       )
    """

    alter_table_query = """
    ALTER TABLE fact_waste
    ADD CONSTRAINT fact_waste_fk_regions FOREIGN KEY (region_ref) REFERENCES dim_regions(region_id),
    ADD CONSTRAINT fact_waste_fk_years FOREIGN KEY (year) REFERENCES dim_years(year),
    ADD CONSTRAINT fact_waste_fk_categories FOREIGN KEY (cate_ref) REFERENCES dim_waste_category(cate_id);
    """


class FactExpensesQueries:
    """
    Contains SQL queries related to the fact_expenses table.
    """

    drop_table_query = """
    DROP TABLE IF EXISTS fact_expenses;
    """

    create_table_query = """
    CREATE TABLE fact_expenses (
        region_ref INTEGER,
        year INTEGER,
        cate_ref INTEGER,
        expenses_amount FLOAT
    );
    """

    alter_table_query = """
    ALTER TABLE fact_expenses
    ADD CONSTRAINT fact_expenses_fk_regions FOREIGN KEY (region_ref) REFERENCES dim_regions(region_id),
    ADD CONSTRAINT fact_expenses_fk_years FOREIGN KEY (year) REFERENCES dim_years(year),
    ADD CONSTRAINT fact_expenses_fk_categories FOREIGN KEY (cate_ref) REFERENCES dim_expenses_category(cate_id);
    """
