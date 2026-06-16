import pandas as pd
import numpy as np
import hashlib
import os


def mascarar_dados_barbearia():
    # Definição dos caminhos absolutos das PASTAS
    pasta_origem = "C:/Users/davih/OneDrive/Documentos/Consultorias/Barbearias/Projeto Jhow/Base de dados"
    pasta_destino = "C:/Users/davih/OneDrive/Documentos/Consultorias/Barbearias/Projeto Jhow/data"

    # Cria a pasta 'data' caso ela ainda não exista no projeto
    if not os.path.exists(pasta_destino):
        os.makedirs(pasta_destino)
        print(f"📂 Pasta '{pasta_destino}' criada com sucesso.")

    print("⏳ Iniciando a higienização e anonimização dos dados sensíveis...")

    # 1. MASCARAMENTO DA TABELA: atendimentos_rows.csv
    caminho_atendimentos = os.path.join(pasta_origem, "atendimentos_rows.csv")
    if os.path.exists(caminho_atendimentos):
        df_atendimentos = pd.read_csv(caminho_atendimentos)

        # Data Quality: Força limpeza de strings para evitar nulos disfarçados
        df_atendimentos['nome_cliente'] = df_atendimentos['nome_cliente'].astype(str).str.strip()
        df_atendimentos['nome_cliente'] = df_atendimentos['nome_cliente'].replace(['nan', 'NaN', 'None', ''], np.nan)

        df_atendimentos['contato_whatsapp'] = df_atendimentos['contato_whatsapp'].astype(str).str.strip()
        df_atendimentos['contato_whatsapp'] = df_atendimentos['contato_whatsapp'].replace(
            ['nan', 'NaN', 'None', '', '0', '0.0'], np.nan)

        # --- 1️⃣ CRIAÇÃO DO MAPA DE NOMES ---
        clientes_reais = df_atendimentos['nome_cliente'].dropna().unique()
        nomes_ficticios = [f"Cliente {i + 1}" for i in range(len(clientes_reais))]
        np.random.shuffle(nomes_ficticios)
        mapa_nomes = dict(zip(clientes_reais, nomes_ficticios))

        # --- 2️⃣ CRIAÇÃO DO MAPA DE TELEFONES (ALFANUMÉRICO INDEPENDENTE) ---
        telefones_reais = df_atendimentos['contato_whatsapp'].dropna().unique()
        mapa_telefones = {}
        for tel_real in telefones_reais:
            # Gera um hash único baseado no próprio número de telefone para garantir consistência
            hash_objeto = hashlib.md5(str(tel_real).encode('utf-8'))
            hash_curto = hash_objeto.hexdigest()[:7].upper()
            mapa_telefones[tel_real] = f"119{hash_curto}"

        # --- 3️⃣ APLICAÇÃO LINHA POR LINHA SEM DEPENDÊNCIAS ---
        novos_nomes = []
        novos_telefones = []

        for index, linha in df_atendimentos.iterrows():
            nome_orig = linha['nome_cliente']
            tel_orig = linha['contato_whatsapp']

            # Trata o NOME de forma independente
            if pd.isna(nome_orig):
                novos_nomes.append(np.nan)
            else:
                novos_nomes.append(mapa_nomes.get(nome_orig, f"Cliente_Anonimo_{index}"))

            # Trata o TELEFONE de forma independente (Garante que os números soltos sejam mascarados!)
            if pd.isna(tel_orig):
                novos_telefones.append(np.nan)
            else:
                novos_telefones.append(mapa_telefones.get(tel_orig, f"119UNK{index}"))

        # Substitui as colunas originais pelas listas 100% processadas
        df_atendimentos['nome_cliente'] = novos_nomes
        df_atendimentos['contato_whatsapp'] = novos_telefones

        # Exporta a base tratada para a pasta segura de produção
        df_atendimentos.to_csv(os.path.join(pasta_destino, "atendimentos_rows.csv"), index=False, encoding='utf-8')
        print("✅ Tabela 'atendimentos_rows' mascarada com sucesso de forma independente e salva em /data.")
    else:
        print(f"❌ Erro: 'atendimentos_rows.csv' não foi encontrado em: {pasta_origem}")

    # 2. COPIA DE DIRETÓRIO: servicos_rows.csv
    caminho_servicos = os.path.join(pasta_origem, "servicos_rows.csv")
    if os.path.exists(caminho_servicos):
        df_servicos = pd.read_csv(caminho_servicos)
        df_servicos.to_csv(os.path.join(pasta_destino, "servicos_rows.csv"), index=False, encoding='utf-8')
        print("✅ Tabela 'servicos_rows' copiada para /data.")
    else:
        print(f"❌ Erro: 'servicos_rows.csv' não foi encontrado em: {pasta_origem}")

    print("🚀 Pipeline concluído! Bloqueio total aplicado sobre nomes e telefones isolados.")


if __name__ == "__main__":
    mascarar_dados_barbearia()