-- app_db
CREATE TABLE IF NOT EXISTS public.sales_data (
    order_id PRIMARY KEY,
    order_date date,
    customer_id integer,
    customer_name character varying(255) COLLATE pg_catalog."default",
    product_id integer,
    product_names character varying(255) COLLATE pg_catalog."default",
    categories character varying(100) COLLATE pg_catalog."default",
    quantity integer,
    price numeric(10, 2),
    total numeric(10, 2)
);