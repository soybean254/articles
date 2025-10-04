import json
def get_articles():
    with open('articles.json', 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data

def save_article(name, text):
    with open('articles.json', 'r', encoding='utf-8') as file:
        data = json.load(file)
    data[name] = text

    with open('articles.json', 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False)
      
def delete_article(name):
        with open('articles.json', 'r', encoding='utf-8') as file:
            data = json.load(file)
        if name in data:
            del  data[name]

        with open('articles.json', 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False)

    


if __name__ == '__main__':
    print(get_articles())
    save_article('test', 'text')
    delete_article('test')