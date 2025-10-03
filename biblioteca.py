class Livro:
    def _init_(self, titulo, autor, disponivel=True):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = disponivel

    def _repr_(self):
        status = "Disponível" if self.disponivel else "Emprestado"
        return f"{self.titulo} - {self.autor} ({status})"


class Biblioteca:
    def _init_(self):
        self.livros = []

    def adicionar_livro(self, livro: Livro):
        """Adicionar um livro na lista da biblioteca"""
        self.livros.append(livro)

    def emprestar_livro(self, titulo: str):
        """Só empresta se o livro estiver disponível"""
        for livro in self.livros:
            if livro.titulo == titulo and livro.disponivel:
                livro.disponivel = False
                return True
        return False

    def devolver_livro(self, titulo: str):
        """Devolver um livro e marcar como disponível"""
        for livro in self.livros:
            if livro.titulo == titulo and not livro.disponivel:
                livro.disponivel = True
                return True
        return False
