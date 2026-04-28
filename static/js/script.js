document.addEventListener('DOMContentLoaded', () => {
    const container = document.getElementById('lista-produtos');
    const inputBusca = document.getElementById('inputBusca');
    let todosOsProdutos = [];

    // Busca os produtos da API do Python
    fetch('/api/produtos')
        .then(response => response.json())
        .then(data => {
            todosOsProdutos = data;
            renderizarProdutos(todosOsProdutos);
        })
        .catch(error => {
            console.error('Erro ao carregar:', error);
            container.innerHTML = '<p>Erro ao carregar o catálogo. Verifique o servidor.</p>';
        });

    // Função para montar o HTML dos produtos na tela
    function renderizarProdutos(lista) {
        container.innerHTML = ''; // Limpa o container
        
        if (lista.length === 0) {
            container.innerHTML = '<p>Nenhuma peça encontrada.</p>';
            return;
        }

        lista.forEach(prod => {
            const card = `
                <div class="card-produto">
                    <div class="img-container">
                        <img src="${prod.imagem}" alt="${prod.nome}" onerror="this.src='https://via.placeholder.com/150?text=Crochê'">
                    </div>
                    <div class="info">
                        <span class="categoria-tag">${prod.categoria}</span>
                        <h3>${prod.nome}</h3>
                        <div class="footer-card">
                            <p class="preco">R$ ${prod.preco.toFixed(2)}</p>
                            <button class="btn-pedir" onclick="fazerPedido('${prod.nome}')">Pedir</button>
                        </div>
                    </div>
                </div>
            `;
            container.innerHTML += card;
        });
    }

    // Filtro de busca em tempo real
    inputBusca.addEventListener('input', (e) => {
        const termo = e.target.value.toLowerCase();
        const filtrados = todosOsProdutos.filter(p => 
            p.nome.toLowerCase().includes(termo) || 
            p.categoria.toLowerCase().includes(termo)
        );
        renderizarProdutos(filtrados);
    });
});

// Função simples de pedido (pode ser integrada ao WhatsApp depois)
function fazerPedido(nomeProduto) {
    alert(`Olá! Você selecionou: ${nomeProduto}. Em breve adicionaremos a integração direta com WhatsApp!`);
}