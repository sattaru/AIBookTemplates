# Author: Praveen Sattaru
# Check the file behind the black bars
def hits(layers):
    return [k for k, v in layers.items() if 'Zorin' in v]
data = {'view': '*****', 'body': 'Zorin', 'meta': ''}
assert hits(data) == ['body']
data.update(body='', meta='Zorin')
assert hits(data) == ['meta']
data['meta'] = ''
assert not hits(data)
print("Recipe 50 passed")
