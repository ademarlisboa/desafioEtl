import pandas as pd

# 1. EXTRAÇÃO (Extract)
# Criando uma lista de usuários com dados propositalmente despadronizados
usuarios = [
    {"nome": "ADRIANO SILVA", "telefone": "11912345678", "profissao": "Analista", "cidade": "SÃO PAULO"},
    {"nome": "maria Oliveira", "telefone": "21988887777", "profissao": "Cientista de Dados", "cidade": "rio de janeiro"},
    {"nome": "roberto GOMES", "telefone": "31955554444", "profissao": "Engenheiro de IA", "cidade": "belo horizonte"},
    {"nome": "Aline SilvA", "telefone": "41900001111", "profissao": "Gerente de Projetos", "cidade": "curitiba"}
]

df = pd.DataFrame(usuarios)

# 2. TRANSFORMAÇÃO (Transform)
# Padronizando os nomes para 'Título' (Ex: adriano silva -> Adriano Silva)
df['nome'] = df['nome'].str.title()
df['cidade'] = df['cidade'].str.title()

# Formatando o telefone para o padrão (XX) XXXXX-XXXX
def formatar_telefone(tel):
    return f"({tel[:2]}) {tel[2:7]}-{tel[7:]}"

df['telefone'] = df['telefone'].apply(formatar_telefone)

# 3. CARGA (Load)
# Salvando o resultado em um CSV
df.to_csv("usuarios_processados.csv", index=False, encoding='utf-8')

print("--- Dados Processados com Sucesso ---")
print(df)
