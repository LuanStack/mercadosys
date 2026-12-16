
from repositories import historico_venda_repository


def listar_vendas():
    return historico_venda_repository.listar_vendas()


def consultar_venda(venda_id):
    if not isinstance(venda_id, int) or isinstance(venda_id, bool):
        raise ValueError("Informe um código de venda válido.")

    if venda_id <= 0:
        raise ValueError("O código da venda deve ser maior que zero.")

    venda = historico_venda_repository.buscar_venda_por_id(
        venda_id
    )

    if not venda:
        raise ValueError("Venda não encontrada.")

    return venda


def consultar_itens_venda(venda_id):
    venda = consultar_venda(venda_id)

    return historico_venda_repository.listar_itens_da_venda(
        venda["id"]
    )
