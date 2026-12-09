from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'secret-key-for-flash-messages'

# Хранение данных в памяти: список словарей
books = [
    {'id': 1, 'title': 'Война и мир', 'author': 'Лев Толстой', 'year': 1869, 'genre': 'Роман'},
    {'id': 2, 'title': 'Преступление и наказание', 'author': 'Фёдор Достоевский', 'year': 1866, 'genre': 'Роман'},
    {'id': 3, 'title': 'Мастер и Маргарита', 'author': 'Михаил Булгаков', 'year': 1966, 'genre': 'Мистика'},
    {'id': 4, 'title': '451 градус по Фаренгейту', 'author': 'Рэй Брэдбери', 'year': 1953, 'genre': 'Антиутопия'},
]

next_id = 5  # счётчик для генерации новых id


@app.route('/')
def index():
    """Главная страница: список книг с поиском по названию."""
    query = request.args.get('search', '').strip()
    if query:
        filtered = [b for b in books if query.lower() in b['title'].lower()]
    else:
        filtered = books
    return render_template('index.html', books=filtered, query=query)


@app.route('/book/<int:book_id>')
def detail(book_id):
    """Страница деталей одной книги."""
    book = next((b for b in books if b['id'] == book_id), None)
    if book is None:
        flash('Книга не найдена', 'error')
        return redirect(url_for('index'))
    return render_template('detail.html', book=book)


@app.route('/add', methods=['GET', 'POST'])
def add():
    """Добавление новой книги (отдельный шаблон add.html)."""
    global next_id
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        author = request.form.get('author', '').strip()
        year = request.form.get('year', '').strip()
        genre = request.form.get('genre', '').strip()

        if not title or not author:
            flash('Название и автор обязательны', 'error')
            return render_template('add.html')

        try:
            year_int = int(year) if year else None
        except ValueError:
            flash('Год должен быть числом', 'error')
            return render_template('add.html')

        new_book = {
            'id': next_id,
            'title': title,
            'author': author,
            'year': year_int,
            'genre': genre
        }
        books.append(new_book)
        next_id += 1
        flash('Книга успешно добавлена', 'success')
        return redirect(url_for('index'))

    return render_template('add.html')


@app.route('/edit/<int:book_id>', methods=['GET', 'POST'])
def edit(book_id):
    """Редактирование существующей книги."""
    book = next((b for b in books if b['id'] == book_id), None)
    if book is None:
        flash('Книга не найдена', 'error')
        return redirect(url_for('index'))

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        author = request.form.get('author', '').strip()
        year = request.form.get('year', '').strip()
        genre = request.form.get('genre', '').strip()

        if not title or not author:
            flash('Название и автор обязательны', 'error')
            return render_template('edit.html', book=book)

        try:
            year_int = int(year) if year else None
        except ValueError:
            flash('Год должен быть числом', 'error')
            return render_template('edit.html', book=book)

        book['title'] = title
        book['author'] = author
        book['year'] = year_int
        book['genre'] = genre
        flash('Книга успешно обновлена', 'success')
        return redirect(url_for('detail', book_id=book_id))

    return render_template('edit.html', book=book)


@app.route('/delete/<int:book_id>', methods=['POST'])
def delete(book_id):
    """Удаление книги."""
    global books
    book = next((b for b in books if b['id'] == book_id), None)
    if book is None:
        flash('Книга не найдена', 'error')
    else:
        books = [b for b in books if b['id'] != book_id]
        flash('Книга удалена', 'success')
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)