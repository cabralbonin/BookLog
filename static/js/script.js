document.getElementById('searchForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const query = e.target.querySelector('input').value;
    const resultsDiv = document.getElementById('searchResults');

    const response = await fetch(`/buscar/livros?q=${encodeURIComponent(query)}`);
    const data = await response.json();

    resultsDiv.innerHTML = '';
    if (response.ok) {
        data.livros.forEach((livro) => {
            const item = document.createElement('div');
            item.className = 'list-group-item';
            item.innerHTML = `<h5>${livro.titulo} - ${livro.autor}</h5><p>Gênero: ${livro.genero} | Média: ${livro.media_avaliacao.toFixed(2)}</p>`;
            resultsDiv.appendChild(item);
        });
    } else {
        resultsDiv.innerHTML = `<div class="text-danger">${data.message}</div>`;
    }
});
