document.addEventListener('DOMContentLoaded', () => {
    carregarProdutosAdmin();

    // Lógica para cadastrar novo produto
    document.getElementById('form-add').addEventListener('submit', function(e) {
        e.preventDefault(); // Impede a página de recarregar
        
        const novoProduto = {
            nome: document.getElementById('nome').value,
            preco: parseFloat(document.getElementById('preco').value),
            categoria: document.getElementById('categoria').value,
            imagem: document.getElementById('imagem').value
        };

        // Envia para o Python salvar no banco
        fetch('/api/produtos', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(novoProduto)
        })
        .then(response => response.json())
        .then(data => {
            alert(data.mensagem);
            this.reset(); // Limpa o formulário
            carregarProdutosAdmin(); // Recarrega a lista na tela
        })
        .catch(error => console.error('Erro:', error));
    });
});

// Função para buscar os produtos e mostrar no painel admin
function carregarProdutosAdmin() {
    fetch('/api/produtos')
        .then(response => response.json())
        .then(data => {
            const container = document.getElementById('lista-admin');
            container.innerHTML = ''; // Limpa a lista atual
            
            data.forEach(prod => {
                const card = `
                    <div class="card-produto">
                        <img src="${prod.imagem}" alt="${prod.nome}">
                        <div class="info">
                            <h3>${prod.nome}</h3>
                            <p class="preco">R$ ${prod.preco.toFixed(2)}</p>
                            <p style="font-size: 12px; color: #666;">Categoria: ${prod.categoria}</p>
                        </div>
                        <button onclick="deletarProduto(${prod.id})" class="btn-deletar">Excluir</button>
                    </div>
                `;
                container.innerHTML += card;
            });
        });
}

// Função para deletar um produto
function deletarProduto(id) {
    if(confirm("Tem certeza que deseja excluir esta peça?")) {
        fetch(`/api/produtos/${id}`, { method: 'DELETE' })
        .then(response => response.json())
        .then(data => {
            carregarProdutosAdmin(); // Atualiza a lista na tela
        });
    }
}