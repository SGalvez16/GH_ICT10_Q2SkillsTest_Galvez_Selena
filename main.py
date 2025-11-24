from pyscript import display
from js import document 

tennis_club = {
    'Description': 'A club for tennis enthusiasts.',
    'Meeting Time': 'Monday 3 PM',
    'Location': 'Gym Hall',
    'Advisor': 'Mr. De Guzman',
    'Number of Members': 25,
    'Category': 'Sports',
}

math_club = {
    'Description': 'A club for math lovers.',
    'Meeting Time': 'Tuesday 2 PM',
    'Location': 'Room 101',
    'Advisor': 'Mrs. Alfaro',
    'Number of Members': 30,
    'Category': 'Academic',
}

music_club = {
    'Description': 'A club for students who love music.',
    'Meeting Time': 'Wednesday 4 PM',
    'Location': 'Music Room',
    'Advisor': 'Mr. Ortiz',
    'Number of Members': 20,
    'Category': 'Arts',
}

debate_club = {
    'Description': 'A club for debate lovers.',
    'Meeting Time': 'Thursday 3 PM',
    'Location': 'Room 202',
    'Advisor': 'Ms. Jimenez',
    'Number of Members': 15,
    'Category': 'Academic',
}

club_names = ['Tennis Club', 'Math Club', 'Music Club', 'Debate Club']
club_dicts = [tennis_club, math_club, music_club, debate_club]
clubs = dict(zip(club_names, club_dicts))

def sample_function(e):
    selected_club = document.getElementById('clubs').value  
    club_info = clubs[selected_club]  

    club_information = f"""
    {selected_club}
    ----------------------
    Description: {club_info['Description']}
    Meeting Time: {club_info['Meeting Time']}
    Location: {club_info['Location']}
    Advisor: {club_info['Advisor']}
    Number of Members: {club_info['Number of Members']}
    Category: {club_info['Category']}
    ----------------------
    """

    document.getElementById('output').innerText = club_information