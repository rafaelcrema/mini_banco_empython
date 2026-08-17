import os
import datetime as td
from fpdf import FPDF

saldo = 0
Valor_saque = 0
transacao = []
extrato_deposito = 'Não tem deposito redesente'
extrato_saque = 'Não tem saque resente'

#Função do extrado PDF
def gerar_extrato_pdf():
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, 'BANCO CREMA', new_x='LMARGIN', new_y='NEXT', align='C')

    # Data da emissão
    data_emissai = td.datetime.now().strftime('%d/%m/%Y %H:%M:%S')

    pdf.set_font('Arial', size=10)
    pdf.cell(
        0,
        8,
        f'Extrato gerado em: {data_emissai}',
        new_x='LMARGIN',
        new_y='NEXT',
        align='C'
    )

    pdf.ln(5)

    #Título das transações
    pdf.set_font('Arial','B',13)
    pdf.cell(
        0,
        10,
        'Transação realizada',
        new_x='LMARGIN',
        new_y='NEXT'
    )

    #Verificar se a lista está vazia
    if not transacao:
        pdf.cell(
            0,
            8,
            'Nenhuma transação realizada',
            new_x='LMARGIN',
            new_y='NEXT'
        )

    else:
        # Percorre depósitos e saques
        for item in transacao:
            data_formatada = item['data'].strftime(
                '%d/%m/%Y %H:%M:%S'
            )

            if item['tipo'] == 'Depósito':
                sinal = '+'
            else:
                sinal = '-'

            texto = (
                f'{data_formatada} |'
                f'{item['tipo']}: '
                f'{sinal} R$ {item['valor']:.2f}'
            )

            pdf.cell(
                0,
                8,
                texto,
                new_x="LMARGIN",
                new_y="NEXT"
            )

    pdf.ln(5)

    #Salto atual
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(
        0,
        10,
        f'Saldo atual: R$ {saldo:.2f}',
        new_x="LMARGIN",
        new_y="NEXT"
    )

    nome_arquivo = 'extrato_banco_crema.pdf'

    pdf.output(nome_arquivo)
    os.startfile(nome_arquivo)

while True:
    #Escolha de opecação
    print('-----------------\n---BANCO CREMA---\n-----------------')
    operacao = input(
        "Escolha a operação desejada:\n"
        "Digite:\n"
        "1. Saldo\n"
        "2. Depósito\n"
        "3. Saque\n"
        "4. Extrato na tela\n"
        "5. Gerar extrato PDF\n"
        "6. Sair\n"
        ">"
    )

    operacao = operacao.strip().lower()
    
    #if de escolha saque
    if operacao in ['1', 'saldo' ]:
        #Id de vor para saldo postivo ou negativo
        if saldo < 0:
            print('------------\nSeu salto é:\n\033[31mR${:.2f}\033[m\n'.format(saldo))
        else:
            print('------------\nSeu salto é:\n\033[32mR${:.2f}\033[m\n'.format(saldo))

    #elif escolha depósito
    elif operacao in ['2', 'deposito', 'depósito' ]:
        valor_add = int(input('Digite o valor do depósito:\nR$:>'))
        saldo += valor_add

        transacao.append({
                'tipo': 'Depósito',
                'valor': valor_add,
                'data': td.datetime.now()
                })


        #Calcula o data e hora da transação
        extrato_deposito = td.datetime.now().strftime('%d/%m/%Y %H:%M:%S')

        print('Depósito de \033[32mR${:.2f}\033[m feito com sucesso!\n{}'.format(valor_add,extrato_deposito))

    #elif escolha de Saque
    elif operacao in ['3', 'saque']:
        Valor_saque = int(input('Digite o valor do saque:\nR$:>'))
        saldo -= Valor_saque

        transacao.append({
                'tipo': 'Saque',
                'valor': Valor_saque,
                'data': td.datetime.now()
                })

        #Calcula o data e hora da transação
        extrato_saque = td.datetime.now().strftime('%d/%m/%Y %H:%M:%S')

        print('Saque de \033[31mR$ -{:.2f}\033[m feito com sucesso!\n{}'.format(Valor_saque,extrato_saque))

    #elif EXTRATO
    elif operacao in ['4', 'extrato']:
        if saldo < 0:
            print(f'---EXTRATO---\nSaldo: R$\033[31m{saldo:.2f}\033[m')
        else:
            print(f'---EXTRATO---\nSaldo: R$\033[32m{saldo:.2f}\033[m')

    elif operacao in ['5', 'gerar extrato', 'pdf']:
        gerar_extrato_pdf()
        print('Extrato PDF gerado com sucesso!')

    elif operacao in ['6', 'sair']:
        print('Obrigado por utilizar oo Banco Crema!')
        break