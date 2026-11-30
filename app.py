import streamlit as st
from produto import Produto
from venda import Venda
from pagamento_debito import PagamentoDebito
from pagamento_pix import PagamentoPix
from pagamento_dinheiro import PagamentoDinheiro
from pagamento_cartao import PagamentoCartao

st.title("Sistema de Vendas")


if "venda_atual" not in st.session_state:
    st.session_state.venda_atual = Venda()


if "historico_vendas" not in st.session_state:
    st.session_state.historico_vendas = []


st.subheader("Adicionar Item")

descricao = st.text_input("Descrição do produto", "mouse")
preco = st.number_input("Preço unitário", min_value=1.0, value=100.0)
qtd = st.number_input("Quantidade", min_value=1, value=1)

if st.button("Adicionar à venda"):
    p = Produto(descricao, preco, estoque=999)
    if st.session_state.venda_atual.adicionar_item(p, qtd):
        st.success(f"{descricao} adicionado!") 
    else:
        st.error("Estoque insuficiente.")


venda = st.session_state.venda_atual

if venda.itens:
    st.subheader("Itens na Venda Atual")
    dados_tabela = []
    for item in venda.itens:
        dados_tabela.append({
            "Produto": item.produto.descricao,
            "Qtd": item.quantidade,
            "Preço": item.produto.preco_unitario,
            "Subtotal": item.valor
        })
    st.table(dados_tabela)
    st.write(f"**Total: R$ {venda.calcular_valor_total():.2f}**")

    st.subheader("Finalizar Pagamento")
    opcao = st.selectbox(
        "Forma de pagamento",
        ["Débito", "Pix", "Dinheiro", "Cartão"]
    )

    if st.button("Finalizar Venda"):
        total = venda.calcular_valor_total()
        if opcao == "Débito":
            pag = PagamentoDebito(total)
        elif opcao == "Pix":
            pag = PagamentoPix(total)
        elif opcao == "Dinheiro":
            pag = PagamentoDinheiro(total)
        else:
            pag = PagamentoCartao(total)

        valor_final = venda.finalizar_venda(pag)
        
       
        st.session_state.historico_vendas.append(venda)
        
        st.success(f"Venda finalizada! Valor a pagar: R$ {valor_final:.2f}")

        
        st.session_state.venda_atual = Venda()
        st.rerun()
else:
    st.info("Nenhum item adicionado à venda atual.")


st.markdown("---")
st.subheader("Histórico de Vendas Finalizadas")

if len(st.session_state.historico_vendas) == 0:
    st.write("Nenhuma venda finalizada ainda.")
else:
    
    for i, venda_passada in enumerate(st.session_state.historico_vendas):
        with st.expander(f"Venda {i+1} - Total: R$ {venda_passada.calcular_valor_total():.2f}"):
            st.text(str(venda_passada)) 


st.sidebar.metric("Vendas no sistema", Venda.get_quantidade_vendas())