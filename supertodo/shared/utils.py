def get_unique_slug(filter, slug):
    formatted_slug =  slug
    iterator = 0
    while(filter(slug = formatted_slug).exists()):
        formatted_slug = f'{slug}-{iterator}'
        iterator += 1
    return formatted_slug