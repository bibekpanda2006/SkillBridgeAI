LEARNING_RESOURCES = {

    'Python': {
        'priority': 'High',
        'recommendation': 'Practice Python fundamentals and build small projects.'
    },

    'Django': {
        'priority': 'High',
        'recommendation': 'Build a CRUD web application using Django.'
    },

    'SQL': {
        'priority': 'High',
        'recommendation': 'Learn database queries, joins and database design.'
    },

    'Git': {
        'priority': 'Medium',
        'recommendation': 'Learn Git basics, version control and GitHub workflow.'
    },

    'GitHub': {
        'priority': 'Medium',
        'recommendation': 'Create a GitHub profile and upload your projects.'
    },

    'Docker': {
        'priority': 'Medium',
        'recommendation': 'Learn Docker basics and containerize a project.'
    },

    'Machine Learning': {
        'priority': 'High',
        'recommendation': 'Learn supervised learning and build an ML project.'
    },

    'Data Analysis': {
        'priority': 'High',
        'recommendation': 'Practice data cleaning, visualization and analysis.'
    },

    'HTML': {
        'priority': 'Medium',
        'recommendation': 'Learn HTML fundamentals and build web pages.'
    },

    'CSS': {
        'priority': 'Medium',
        'recommendation': 'Practice responsive design and modern layouts.'
    },

    'JavaScript': {
        'priority': 'High',
        'recommendation': 'Learn JavaScript fundamentals and DOM manipulation.'
    },

    'React': {
        'priority': 'Medium',
        'recommendation': 'Build a small frontend application using React.'
    },

    'REST API': {
        'priority': 'Medium',
        'recommendation': 'Learn API concepts and build REST APIs.'
    },

    'FastAPI': {
        'priority': 'Medium',
        'recommendation': 'Learn FastAPI and build a simple backend API.'
    },
}


def generate_learning_roadmap(missing_skills):

    roadmap = []

    for skill in missing_skills:

        resource = LEARNING_RESOURCES.get(
            skill,
            {
                'priority': 'Medium',
                'recommendation':
                    f'Learn {skill} and build a practical project.'
            }
        )

        roadmap.append({
            'skill': skill,
            'priority': resource['priority'],
            'recommendation': resource['recommendation'],
        })

    return roadmap