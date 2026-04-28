document.addEventListener('DOMContentLoaded', () => {
    const container = document.getElementById('lista-produtos');
    const inputBusca = document.getElementById('inputBusca');
    let todosOsProdutos = [];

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

    function renderizarProdutos(lista) {
        container.innerHTML = ''; 
        
        if (lista.length === 0) {
            container.innerHTML = '<p>Nenhuma peça encontrada.</p>';
            return;
        }

        lista.forEach(prod => {
            let descricaoCurta = '';
            if (prod.nome.toLowerCase().includes('tapete')) {
                descricaoCurta = 'Ideal para decorar qualquer ambiente com carinho.';
            } else if (prod.nome.toLowerCase().includes('bolsa')) {
                descricaoCurta = 'Estilo e praticidade para acompanhar você em qualquer ocasião.';
            } else {
                descricaoCurta = 'Peça única, feita à mão com muito carinho.';
            }

            const card = `
                <div class="card-produto">
                    <div class="img-container">
                        <img src="${prod.imagem}" alt="${prod.nome}" onerror="this.src='https://via.placeholder.com/280x200?text=Crochê'">
                        <span class="categoria-tag">${prod.categoria}</span>
                    </div>
                    <div class="info">
                        <h3>${prod.nome}</h3>
                        <p class="desc">${descricaoCurta}</p>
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

    inputBusca.addEventListener('input', (e) => {
        const termo = e.target.value.toLowerCase();
        const filtrados = todosOsProdutos.filter(p => 
            p.nome.toLowerCase().includes(termo) || 
            p.categoria.toLowerCase().includes(termo)
        );
        renderizarProdutos(filtrados);
    });
});

function fazerPedido(nomeProduto) {
    alert(`Olá! Você selecionou: ${nomeProduto}. Em breve adicionaremos a integração direta com WhatsApp!`);
}