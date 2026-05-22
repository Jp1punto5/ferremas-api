from config.config import tx

def crear_transaccion(buy_order, session_id, amount, return_url):

    response = tx.create(
        buy_order,
        session_id,
        amount,
        return_url
    )

    return response


def confirmar_transaccion(token):

    response = tx.commit(token)

    return response