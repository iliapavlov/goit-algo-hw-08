# AVL Tree Implementation

# AVL Tree Node Class
class AVLNode:
    """Клас вузла AVL-дерева."""
    def __init__(self, key):
        self.key = key
        self.height = 1
        self.left = None
        self.right = None

    def __str__(self, level=0, prefix="Root: "):
        """Рекурсивне представлення дерева у вигляді рядка."""
        ret = "\t" * level + prefix + str(self.key) + "\n"
        if self.left:
            ret += self.left.__str__(level + 1, "L--- ")
        if self.right:
            ret += self.right.__str__(level + 1, "R--- ")
        return ret


def get_height(node):
    """Повертає висоту вузла або 0, якщо вузол порожній."""
    if not node:
        return 0
    return node.height


def get_balance(node):
    """Обчислює баланс вузла: висота лівого - висота правого піддерева."""
    if not node:
        return 0
    return get_height(node.left) - get_height(node.right)


def left_rotate(z):
    """Виконує ліве обертання навколо вузла z."""
    y = z.right
    t2 = y.left

    y.left = z
    z.right = t2

    z.height = 1 + max(get_height(z.left), get_height(z.right))
    y.height = 1 + max(get_height(y.left), get_height(y.right))

    return y


def right_rotate(y):
    """Виконує праве обертання навколо вузла y."""
    x = y.left
    t3 = x.right

    x.right = y
    y.left = t3

    y.height = 1 + max(get_height(y.left), get_height(y.right))
    x.height = 1 + max(get_height(x.left), get_height(x.right))

    return x


def min_value_node(node):
    """Повертає вузол з мінімальним значенням у піддереві."""
    current = node
    while current.left is not None:
        current = current.left
    return current


def insert(root, key):
    """Вставляє новий ключ у дерево та балансує його."""
    if not root:
        return AVLNode(key)

    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        return root  # Дублікати не вставляються

    root.height = 1 + max(get_height(root.left), get_height(root.right))
    balance = get_balance(root)

    # Ліве піддерево занадто високе
    if balance > 1:
        if key < root.left.key:
            return right_rotate(root)
        root.left = left_rotate(root.left)
        return right_rotate(root)

    # Праве піддерево занадто високе
    if balance < -1:
        if key > root.right.key:
            return left_rotate(root)
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root


def delete_node(root, key):
    """Видаляє вузол з дерева та виконує балансування."""
    if not root:
        return root

    if key < root.key:
        root.left = delete_node(root.left, key)
    elif key > root.key:
        root.right = delete_node(root.right, key)
    else:
        # Вузол з одним або без дітей
        if root.left is None:
            temp = root.right
            root = None
            return temp
        if root.right is None:
            temp = root.left
            root = None
            return temp

        # Вузол з двома дітьми: знаходимо мінімальний у правому піддереві
        temp = min_value_node(root.right)
        root.key = temp.key
        root.right = delete_node(root.right, temp.key)

    if root is None:
        return root

    root.height = 1 + max(get_height(root.left), get_height(root.right))
    balance = get_balance(root)

    # Балансування після видалення
    if balance > 1:
        if get_balance(root.left) >= 0:
            return right_rotate(root)
        root.left = left_rotate(root.left)
        return right_rotate(root)

    if balance < -1:
        if get_balance(root.right) <= 0:
            return left_rotate(root)
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root


def find_min_value(node):
    """Повертає мінімальне значення ключа у дереві."""
    if node is None:
        return None
    current = node
    while current.left is not None:
        current = current.left
    return current.key


def sum_tree_values(node):
    """Рекурсивно обчислює суму всіх ключів у дереві."""
    if node is None:
        return 0
    return node.key + sum_tree_values(node.left) + sum_tree_values(node.right)
