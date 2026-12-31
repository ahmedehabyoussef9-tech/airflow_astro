INSERT INTO customers
    (customer_id, customer_name, address, birth_date)
VALUES
    ('456245545', 'Amira', 'Egypt', '1991-02-09'),
    ('134245354', 'Samir', 'Egypt', '1990-01-09'),
    ('678245367', 'Amir', 'Egypt', '1997-03-09'),
    ('765245368', 'Israa', 'Egypt', '1993-04-09'),
    ('134245369', 'Hassan', 'Egypt', '1995-08-09'),
    ('134245360', 'Mina', 'Egypt', '1996-10-09'),
    ('334245365', 'Pola', 'Egypt', '1993-11-09'),
    ('634245365', 'Mohamed', 'Egypt', '1998-07-09')
ON CONFLICT (customer_id) DO NOTHING;