document.addEventListener('DOMContentLoaded', () => {
    carregarProdutosAdmin();

    document.getElementById('form-add').addEventListener('submit', function(e) {
        e.preventDefault(); 
        
        const novoProduto = {
            nome: document.getElementById('nome').value,
            preco: parseFloat(document.getElementById('preco').value),
            categoria: document.getElementById('categoria').value,
            imagem: document.getElementById('imagem').value
        };

        fetch('/api/produtos', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(novoProduto)
        })
        .then(response => response.json())
        .then(data => {
            alert(data.mensagem);
            this.reset(); 
            carregarProdutosAdmin(); 
        })
        .catch(error => console.error('Erro:', error));
    });
});

function carregarProdutosAdmin() {
    fetch('/api/produtos')
        .then(response => response.json())
        .then(data => {
            const container = document.getElementById('lista-admin');
            container.innerHTML = ''; 
            
            data.forEach(prod => {
                const card = `
                    <div class="card-produto">
                        <div class="img-container">
                            <img src="${prod.imagem}" alt="${prod.nome}" onerror="this.src='https://via.placeholder.com/280x200?text=Crochê'">
                        </div>
                        <div class="info">
                            <h3>${prod.nome}</h3>
                            <p class="preco">R$ ${prod.preco.toFixed(2)}</p>
                            <p style="font-size: 12px; color: #666;">Categoria: ${prod.categoria}</p>
                            <button onclick="deletarProduto(${prod.id})" class="btn-deletar" style="margin-top:10px;">Excluir</button>
                        </div>
                    </div>
                `;
                container.innerHTML += card;
            });
        });
}

function deletarProduto(id) {
    if(confirm("Tem certeza que deseja excluir esta peça?")) {
        fetch(`/api/produtos/${id}`, { method: 'DELETE' })
        .then(response => response.json())
        .then(data => {
            carregarProdutosAdmin(); 
        });
    }
}