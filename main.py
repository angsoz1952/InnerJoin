import sqlite3

conn = sqlite3.connect('mercadoLivros.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        cpf TEXT NOT NULL UNIQUE,
        cidade TEXT,
        estado TEXT
    )
''')


cursor.execute('''
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        preco REAL NOT NULL
    )
''')


cursor.execute('''
    CREATE TABLE IF NOT EXISTS pedidos (
        id_pedido INTEGER PRIMARY KEY AUTOINCREMENT,
        id_cliente INTEGER,
        id_produto INTEGER,
        valor REAL,
        FOREIGN KEY (id_cliente) REFERENCES clientes(id)
    )
''')


cursor.execute('''
    CREATE TABLE IF NOT EXISTS item_pedido (
        id_pedido INTEGER,
        id_produto INTEGER,
        quantidade INTEGER,
        FOREIGN KEY (id_pedido) REFERENCES pedidos(id_pedido),
        FOREIGN KEY (id_produto) REFERENCES produtos(id)
    )
''')

conn.commit()

cursor.execute("INSERT INTO clientes (nome, cpf, cidade, estado) VALUES ('Betoa', 'aaa', 'São Paulo', 'SP')")
cursor.execute("INSERT INTO clientes (nome, cpf, cidade, estado) VALUES ('Silvaa', '23456789012aaa', 'Rio de Janeiro', 'RJ')")
cursor.execute("INSERT INTO clientes (nome, cpf, cidade, estado) VALUES ('a', '34567890123aaa', 'Belo Horizonte', 'MG')")    



produtos = [
    ('ProdutoA', 100),
    ('ProdutoB', 150),
    ('ProdutoC', 200)
]
cursor.executemany("INSERT INTO produtos (nome, preco) VALUES (?, ?)", produtos)



pedidos = [
    (1, 1, 100),
    (2, 2, 150),
    (1, 3, 200)
]
cursor.executemany("INSERT INTO pedidos (id_cliente, id_produto, valor) VALUES (?, ?, ?)", pedidos)


#inserir dados na tabela item_pedido
item_pedidos = [    
    (1, 1, 20),
    (2, 2, 10),
    (3, 3, 5)
]
cursor.executemany("INSERT INTO item_pedido (id_pedido, id_produto, quantidade) VALUES (?, ?, ?)", item_pedidos)

conn.commit()


query = '''
    SELECT  p.id_pedido, c.nome, c.cpf, pto.nome, ip.quantidade 
    FROM pedidos p
    INNER JOIN clientes c  ON p.id_cliente = c.id
    INNER JOIN produtos pto  ON p.id_produto = pto.id
    INNER JOIN item_pedido ip ON p.id_pedido = ip.id_pedido
    ORDER BY ip.quantidade DESC
'''

cursor.execute(query)

resultado = cursor.fetchall()

print("Detalahamento dos Pedidos:")
print("-" * 50)
for linha in resultado:
    print(f"ID Pedido: {linha[0]}, Cliente: {linha[1]}, CPF: {linha[2]}, Produto: {linha[3]}, Quantidade: {linha[4]}")


conn.close()



# Tabela Clientes
# +----+-------+-------+
# | id | nome  | idade |    
# +----+-------+-------+
# | 1  | João  | 20    |
# | 2  | Maria | 22    |
# | 3  | Pedro | 25    |
# +----+-------+-------+


# Tabela Produtos
# +----+----------+-------+
# | id | nome     | preço |
# +----+----------+-------+
# | 1  | ProdutoA | 100   |
# | 2  | ProdutoB | 150   |
# | 3  | ProdutoC | 200   |
# +----+----------+-------+


# Tabela Pedido
# +----+------------+------------+-------+
# | id | cliente_id | produto_id | valor |
# +----+------------+------------+-------+
# | 1  | 1          | 1          | 100   |
# | 2  | 2          | 2          | 150   |
# | 3  | 1          | 3          | 200   |
# +----+------------+------------+-------+