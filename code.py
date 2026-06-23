class Node:
    def __init__(self, content):
        self.left = None
        self.right = None
        self.content = content

class Tree:
    def __init__(self):
        self.root = None

    def add(self, content, root=None):
        if self.root is None:
            self.root = Node(content)
            return

        if root is None:
            root = self.root

        if content > root.content:
            if root.right is None:
                root.right = Node(content)

            else:
                self.add(content, root.right)

        else:
            if root.left is None:
                root.left = Node(content)

            else:
                self.add(content, root.left)

    def search(self, content):
        return self._search(self.root, content)

    def _search(self, root, content):
        if root is None:
            return None

        if content == root.content:
            return root

        if content < root.content:
            return self._search(root.left, content)
        return self._search(root.right, content)

    def remove(self, content):
        self.root = self._remove(self.root, content)

    def _remove(self, root, content):
        if root is None:
            return root

        if content < root.content:
            root.left = self._remove(
                root.left,
                content
            )

        elif content > root.content:
            root.right = self._remove(
                root.right,
                content
            )

        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            temp = self._min_value(root.right)
            root.content = temp.content
            root.right = self._remove(
                root.right,
                temp.content
            )
        return root

    def _min_value(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def printTreeInOrd(self, root=None):
        if root is None:
            root = self.root
        if root:

            if root.left:
                self.printTreeInOrd(root.left)
            print(root.content)
            if root.right:
                self.printTreeInOrd(root.right)

    def printPreOrder(self, root=None):
        if root is None:
            root = self.root
        if root:
            print(root.content)
            if root.left:
                self.printPreOrder(root.left)
            if root.right:
                self.printPreOrder(root.right)

    def printPostOrder(self, root=None):
        if root is None:
            root = self.root
        if root:
            if root.left:
                self.printPostOrder(root.left)
            if root.right:
                self.printPostOrder(root.right)
            print(root.content)

tree = Tree()

while True:
    print("\n==============================")
    print(" BIBLIOTECA DE JOGOS ")
    print("==============================")
    print("1 - Adicionar jogo")
    print("2 - Remover jogo")
    print("3 - Buscar jogo")
    print("4 - Listar jogos (ordem alfabética)")
    print("5 - Mostrar Pré-Ordem")
    print("6 - Mostrar Pós-Ordem")
    print("7 - Sair")

    option = input("\nEscolha uma opção: ")

    if option == "1":
        game = input("Digite o nome do jogo: ")
        tree.add(game)
        print(f'"{game}" foi adicionado ao catálogo.')

    elif option == "2":
        game = input("Digite o nome do jogo que deseja remover: ")
        tree.remove(game)
        print(f'Operação de remoção concluída para "{game}".')

    elif option == "3":
        game = input("Digite o nome do jogo que deseja buscar: ")
        result = tree.search(game)
        if result:
            print(f'Jogo encontrado: "{result.content}"')
        else:
            print("Jogo não encontrado no catálogo.")

    elif option == "4":
        print("\n===== CATÁLOGO EM ORDEM ALFABÉTICA =====")
        if tree.root is None:
            print("Nenhum jogo cadastrado.")
        else:
            tree.printTreeInOrd()

    elif option == "5":
        print("\n===== PRÉ-ORDEM =====")
        if tree.root is None:
            print("Nenhum jogo cadastrado.")
        else:
            tree.printPreOrder()

    elif option == "6":
        print("\n===== PÓS-ORDEM =====")
        if tree.root is None:
            print("Nenhum jogo cadastrado.")
        else:
            tree.printPostOrder()

    elif option == "7":
        print("Programa encerrado.")
        break
    else:
        print("Opção inválida. Tente novamente.")
