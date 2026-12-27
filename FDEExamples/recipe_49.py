# Author: Praveen Sattaru
# Help applicants retake a blurry page
pages = ['A', 'B', 'C']
def replace(number, upload):
    if upload and 1 <= number <= len(pages):
        pages[number - 1] = upload
replace(2, None)
assert pages == ['A', 'B', 'C']
replace(2, 'D')
assert pages == ['A', 'D', 'C']
print("Recipe 49 passed")
