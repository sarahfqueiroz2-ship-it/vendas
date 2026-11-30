import os
from produto import Produto
from venda import Venda
from pagamento_debito import PagamentoDebito
from pagamento_pix import PagamentoPix
from pagamento_dinheiro import PagamentoDinheiro
from pagamento_cartao import PagamentoCartao

produtos_cadastrados = []
vendas_realizadas = []

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def cadastrar_produto():
    limpar_tela()
    print("--- CADASTRAR PRODUTO ---")
    descricao = input("Descrição do produto: ")
    try:
        preco = float(input("Preço unitário (ex: 10.50): "))
        estoque = int(input("Quantidade em estoque: "))
        
        novo_produto = Produto(descricao, preco, estoque)
        produtos_cadastrados.append(novo_produto)
        print(f"\nProduto '{descricao}' cadastrado com sucesso!")
    except ValueError:
        print("\nErro: Digite valores válidos para preço e estoque.")
    input("\nPressione ENTER para continuar...")

def listar_produtos():
    limpar_tela()
    print("--- LISTA DE PRODUTOS ---")
    if not produtos_cadastrados:
        print("Nenhum produto cadastrado ainda.")
    else:
        for i, p in enumerate(produtos_cadastrados):
            print(f"[{i}] {p.descricao} | Preço: R$ {p.preco_unitario:.2f} | Estoque: {p.estoque}")
    input("\nPressione ENTER para continuar...")

def alterar_produto():
    limpar_tela()
    print("--- ALTERAR PRODUTO ---")
    listar_produtos()
    if not produtos_cadastrados:
        return

    try:
        indice = int(input("Digite o número do produto que deseja alterar: "))
        produto = produtos_cadastrados[indice]
        
        print(f"\nAlterando: {produto.descricao}")
        nova_desc = input(f"Nova descrição (Atual: {produto.descricao}): ")
        novo_preco = input(f"Novo preço (Atual: {produto.preco_unitario}): ")
        
        if nova_desc:
            produto.descricao = nova_desc
        if novo_preco:
            produto.preco_unitario = float(novo_preco)
            
        print("\nProduto alterado com sucesso!")
    except (ValueError, IndexError):
        print("\nErro: Índice inválido ou valor incorreto.")
    input("\nPressione ENTER para continuar...")

def realizar_venda():
    limpar_tela()
    print("--- REALIZAR VENDA ---")
    if not produtos_cadastrados:
        print("Nenhum produto cadastrado para vender.")
        input("\nPressione ENTER para continuar...")
        return

    venda = Venda()
    
    while True:
        limpar_tela()
        print("--- ADICIONAR ITENS À VENDA ---")
        listar_produtos()
        
        try:
            indice = int(input("\nDigite o número do produto (ou -1 para finalizar a venda): "))
            if indice == -1:
                break
                
            produto = produtos_cadastrados[indice]
            qtd = int(input(f"Quantidade de '{produto.descricao}': "))
            
            if venda.adicionar_item(produto, qtd):
                print(f"\n{qtd}x {produto.descricao} adicionado(s)!")
            else:
                print("\nErro: Estoque insuficiente.")
        except (ValueError, IndexError):
            print("\nErro: Entrada inválida.")
        input("Pressione ENTER para continuar...")

    if not venda.itens:
        print("\nVenda cancelada (nenhum item adicionado).")
        input("\nPressione ENTER para continuar...")
        return

    limpar_tela()
    print(venda) 
    
    print("\n--- FORMA DE PAGAMENTO ---")
    print("1. Débito")
    print("2. Pix (5% desc)")
    print("3. Dinheiro (3% desc)")
    print("4. Cartão (5% acrésc)")
    opcao = input("Escolha a forma de pagamento: ")
    
    total = venda.calcular_valor_total()
    if opcao == '1':
        pag = PagamentoDebito(total)
    elif opcao == '2':
        pag = PagamentoPix(total)
    elif opcao == '3':
        pag = PagamentoDinheiro(total)
    else:
        pag = PagamentoCartao(total)
        
    valor_final = venda.finalizar_venda(pag)
    vendas_realizadas.append(venda) 
    
    print(f"\nVenda finalizada com sucesso! Valor final a pagar: R$ {valor_final:.2f}")
    input("\nPressione ENTER para continuar...")

def relatorio_vendas():
    limpar_tela()
    print("--- RELATÓRIO DE VENDAS ---")
    if not vendas_realizadas:
        print("Nenhuma venda realizada ainda.")
    else:
        for i, v in enumerate(vendas_realizadas):
            print(f"\n--- Venda {i+1} ---")
            print(v) 
    input("\nPressione ENTER para continuar...")

def menu_principal():
    while True:
        limpar_tela()
        print("==================================")
        print("       SISTEMA DE VENDAS          ")
        print("==================================")
        print("1. Cadastrar produto")
        print("2. Alterar Produto")
        print("3. Listar produtos")
        print("4. Realizar venda")
        print("5. Relatório de vendas")
        print("0. Sair")
        print("==================================")
                # Adicione essa linha no menu_principal, antes do input
        print(f"Total de vendas no sistema: {Venda.get_quantidade_vendas()}")
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            cadastrar_produto()
        elif opcao == '2':
            alterar_produto()
        elif opcao == '3':
            listar_produtos()
        elif opcao == '4':
            realizar_venda()
        elif opcao == '5':
            relatorio_vendas()
        elif opcao == '0':
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida!")
            input("Pressione ENTER para tentar novamente...")

if __name__ == "__main__":
    menu_principal()