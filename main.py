#!/usr/bin/env python3
"""
Personalized Learning Path Generator - Llama-Based Education AI
Analyzes strengths/weaknesses and recommends optimal learning resources
Author: Pranay M
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt
from rich.markdown import Markdown
import json

console = Console()

SUBJECTS = {
    1: "Programming", 2: "Data Science", 3: "Machine Learning",
    4: "Web Development", 5: "Mathematics", 6: "Physics",
    7: "Business", 8: "Languages", 9: "Design", 10: "Music"
}

LEARNING_STYLES = ["visual", "auditory", "reading", "kinesthetic", "mixed"]

class LearningPathGenerator:
    def __init__(self, model: str = "llama3.2"):
        self.model = model
        self.student_profile = {
            "name": "",
            "level": "beginner",
            "goals": [],
            "available_hours": 10,
            "learning_style": "mixed",
            "strengths": [],
            "weaknesses": []
        }
    
    def assess_student(self, responses: dict) -> dict:
        prompt = f"""Analyze this student's learning assessment.

Assessment Responses:
{json.dumps(responses, indent=2)}

Return JSON:
{{
    "skill_levels": {{
        "topic": "beginner/intermediate/advanced"
    }},
    "strengths": ["identified strengths"],
    "weaknesses": ["areas needing improvement"],
    "learning_style": "detected learning style",
    "recommended_focus": ["priority areas"],
    "estimated_current_level": "overall level",
    "readiness_for_advanced": true/false,
    "prerequisite_gaps": ["missing foundations"]
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def generate_learning_path(self, subject: str, goal: str, weeks: int = 12) -> dict:
        prompt = f"""Create a personalized {weeks}-week learning path.

Subject: {subject}
Goal: {goal}
Student Profile:
- Level: {self.student_profile['level']}
- Learning Style: {self.student_profile['learning_style']}
- Available Hours/Week: {self.student_profile['available_hours']}
- Strengths: {self.student_profile['strengths']}
- Weaknesses: {self.student_profile['weaknesses']}

Return JSON:
{{
    "path_title": "learning path name",
    "overview": "path description",
    "total_duration": "{weeks} weeks",
    "weekly_commitment": "hours per week",
    "phases": [
        {{
            "phase": 1,
            "name": "phase name",
            "duration": "X weeks",
            "focus": "what to learn",
            "topics": ["topic 1", "topic 2"],
            "resources": [
                {{
                    "type": "video/book/course/practice",
                    "title": "resource name",
                    "platform": "where to find",
                    "estimated_time": "hours",
                    "priority": "required/recommended/optional"
                }}
            ],
            "projects": ["hands-on projects"],
            "milestones": ["what you'll achieve"]
        }}
    ],
    "assessment_points": ["when to test yourself"],
    "success_metrics": ["how to measure progress"],
    "alternative_paths": ["if you want to go deeper"]
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def recommend_resources(self, topic: str, resource_type: str = "all") -> dict:
        prompt = f"""Recommend learning resources for: {topic}

Student Level: {self.student_profile['level']}
Learning Style: {self.student_profile['learning_style']}
Resource Types: {resource_type}

Return JSON:
{{
    "topic": "{topic}",
    "resources": {{
        "courses": [
            {{
                "title": "course name",
                "platform": "Coursera/Udemy/etc",
                "instructor": "if known",
                "duration": "hours",
                "cost": "free/paid",
                "rating": "4.5/5",
                "best_for": "who benefits most"
            }}
        ],
        "books": [
            {{
                "title": "book title",
                "author": "author name",
                "level": "beginner/intermediate/advanced",
                "pages": "approximate"
            }}
        ],
        "videos": [
            {{
                "title": "video/channel",
                "platform": "YouTube/etc",
                "duration": "length"
            }}
        ],
        "practice": [
            {{
                "platform": "where to practice",
                "type": "exercises/projects/challenges"
            }}
        ],
        "communities": ["learning communities to join"]
    }},
    "recommended_order": ["in what order to use resources"],
    "time_investment": "total hours needed"
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def create_study_schedule(self, topics: list, hours_per_week: int) -> dict:
        prompt = f"""Create a weekly study schedule.

Topics to Learn: {topics}
Available Hours/Week: {hours_per_week}
Learning Style: {self.student_profile['learning_style']}

Return JSON:
{{
    "weekly_schedule": {{
        "monday": [
            {{
                "time_slot": "1 hour",
                "activity": "what to study",
                "topic": "topic name",
                "type": "video/reading/practice"
            }}
        ],
        "tuesday": [],
        "wednesday": [],
        "thursday": [],
        "friday": [],
        "saturday": [],
        "sunday": []
    }},
    "daily_structure": {{
        "warm_up": "5 min review",
        "main_learning": "focused study",
        "practice": "hands-on application",
        "reflection": "summarize learning"
    }},
    "break_recommendations": "when to take breaks",
    "weekly_review": "end of week review plan"
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def generate_quiz(self, topic: str, difficulty: str = "medium") -> dict:
        prompt = f"""Generate a self-assessment quiz for: {topic}

Difficulty: {difficulty}
Student Level: {self.student_profile['level']}

Return JSON:
{{
    "quiz_title": "quiz name",
    "questions": [
        {{
            "id": 1,
            "type": "multiple_choice/true_false/short_answer",
            "question": "question text",
            "options": ["A", "B", "C", "D"],
            "correct_answer": "A",
            "explanation": "why this is correct",
            "difficulty": "easy/medium/hard",
            "topic_area": "specific topic tested"
        }}
    ],
    "passing_score": 70,
    "time_limit": "15 minutes",
    "retake_recommendations": "if failed, what to review"
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def track_progress(self, completed_topics: list, quiz_scores: dict) -> dict:
        prompt = f"""Analyze learning progress.

Completed Topics: {completed_topics}
Quiz Scores: {json.dumps(quiz_scores)}
Original Goals: {self.student_profile['goals']}
Identified Weaknesses: {self.student_profile['weaknesses']}

Return JSON:
{{
    "progress_percentage": 65,
    "topics_mastered": ["topics with good scores"],
    "topics_needing_review": ["topics needing work"],
    "skill_improvements": ["improvements since start"],
    "remaining_gaps": ["still weak areas"],
    "adjusted_recommendations": ["updated suggestions"],
    "estimated_time_to_goal": "X weeks remaining",
    "motivational_feedback": "encouraging message",
    "next_steps": ["immediate next actions"]
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def generate_project(self, skills: list, difficulty: str = "intermediate") -> dict:
        prompt = f"""Design a hands-on project to practice these skills: {skills}

Difficulty: {difficulty}
Student Level: {self.student_profile['level']}

Return JSON:
{{
    "project_title": "project name",
    "description": "what you'll build",
    "skills_practiced": ["skills covered"],
    "estimated_time": "hours to complete",
    "steps": [
        {{
            "step": 1,
            "title": "step name",
            "description": "what to do",
            "resources_needed": ["tools/materials"],
            "tips": ["helpful hints"]
        }}
    ],
    "deliverables": ["what to produce"],
    "success_criteria": ["how to know it's done well"],
    "extensions": ["how to make it harder"],
    "portfolio_value": "how this helps your portfolio"
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def _parse_json(self, content: str) -> dict:
        try:
            start = content.find('{')
            end = content.rfind('}') + 1
            if start != -1 and end > start:
                return json.loads(content[start:end])
        except:
            pass
        return {"raw_response": content}


def display_menu():
    table = Table(title="📚 Personalized Learning Path Generator", show_header=True)
    table.add_column("Option", style="cyan", width=6)
    table.add_column("Feature", style="green")
    table.add_column("Description", style="white")
    
    table.add_row("1", "Generate Path", "Create personalized learning path")
    table.add_row("2", "Assess Skills", "Take skills assessment")
    table.add_row("3", "Find Resources", "Get resource recommendations")
    table.add_row("4", "Study Schedule", "Create weekly schedule")
    table.add_row("5", "Self-Quiz", "Generate practice quiz")
    table.add_row("6", "Track Progress", "Analyze your progress")
    table.add_row("7", "Get Project", "Generate hands-on project")
    table.add_row("8", "Update Profile", "Set your learning profile")
    table.add_row("0", "Exit", "Close application")
    
    console.print(table)


def main():
    console.print(Panel.fit(
        "[bold blue]📚 Personalized Learning Path Generator[/bold blue]\n"
        "[green]AI-Powered Adaptive Learning System[/green]\n"
        "[dim]Author: Pranay M[/dim]",
        border_style="blue"
    ))
    
    generator = LearningPathGenerator()
    
    while True:
        display_menu()
        
        choice = Prompt.ask("\n[cyan]Select option[/cyan]", default="0")
        
        if choice == "0":
            console.print("[yellow]Goodbye! Keep learning! 📚[/yellow]")
            break
        
        elif choice == "8":
            generator.student_profile['name'] = Prompt.ask("Your name", default="Student")
            generator.student_profile['level'] = Prompt.ask("Level", 
                choices=["beginner", "intermediate", "advanced"], default="beginner")
            generator.student_profile['learning_style'] = Prompt.ask("Learning style", 
                choices=LEARNING_STYLES, default="mixed")
            generator.student_profile['available_hours'] = IntPrompt.ask("Hours/week available", default=10)
            generator.student_profile['goals'] = Prompt.ask("Learning goals").split(",")
            console.print("[green]✓ Profile updated[/green]")
            continue
        
        with console.status("[bold green]Processing..."):
            if choice == "1":
                console.print("\n[bold]Subjects:[/bold]")
                for sid, name in SUBJECTS.items():
                    console.print(f"  {sid}: {name}")
                subject = SUBJECTS.get(IntPrompt.ask("Subject", default=1), "Programming")
                goal = Prompt.ask("What do you want to achieve?")
                weeks = IntPrompt.ask("Duration (weeks)", default=12)
                path = generator.generate_learning_path(subject, goal, weeks)
                console.print(Panel(Markdown(f"```json\n{json.dumps(path, indent=2)}\n```"),
                                   title="🛤️ Learning Path"))
            
            elif choice == "2":
                console.print("Answer these questions to assess your skills:")
                responses = {
                    "experience": Prompt.ask("Years of experience"),
                    "completed_courses": Prompt.ask("Courses completed"),
                    "projects_built": Prompt.ask("Projects you've built"),
                    "comfortable_topics": Prompt.ask("Topics you're comfortable with"),
                    "struggling_topics": Prompt.ask("Topics you struggle with")
                }
                assessment = generator.assess_student(responses)
                console.print(Panel(Markdown(f"```json\n{json.dumps(assessment, indent=2)}\n```"),
                                   title="📊 Assessment Results"))
            
            elif choice == "3":
                topic = Prompt.ask("Topic to learn")
                resources = generator.recommend_resources(topic)
                console.print(Panel(Markdown(f"```json\n{json.dumps(resources, indent=2)}\n```"),
                                   title="📖 Resources"))
            
            elif choice == "4":
                topics = Prompt.ask("Topics to study (comma-separated)").split(",")
                hours = IntPrompt.ask("Hours per week", default=10)
                schedule = generator.create_study_schedule(topics, hours)
                console.print(Panel(Markdown(f"```json\n{json.dumps(schedule, indent=2)}\n```"),
                                   title="📅 Study Schedule"))
            
            elif choice == "5":
                topic = Prompt.ask("Topic for quiz")
                difficulty = Prompt.ask("Difficulty", choices=["easy", "medium", "hard"], default="medium")
                quiz = generator.generate_quiz(topic, difficulty)
                console.print(Panel(Markdown(f"```json\n{json.dumps(quiz, indent=2)}\n```"),
                                   title="❓ Quiz"))
            
            elif choice == "6":
                completed = Prompt.ask("Completed topics (comma-separated)").split(",")
                scores = {}
                for topic in completed:
                    scores[topic.strip()] = IntPrompt.ask(f"Score for {topic.strip()} (%)", default=75)
                progress = generator.track_progress(completed, scores)
                console.print(Panel(Markdown(f"```json\n{json.dumps(progress, indent=2)}\n```"),
                                   title="📈 Progress Report"))
            
            elif choice == "7":
                skills = Prompt.ask("Skills to practice (comma-separated)").split(",")
                difficulty = Prompt.ask("Difficulty", choices=["beginner", "intermediate", "advanced"], default="intermediate")
                project = generator.generate_project(skills, difficulty)
                console.print(Panel(Markdown(f"```json\n{json.dumps(project, indent=2)}\n```"),
                                   title="🔨 Project Idea"))
        
        console.print("\n" + "="*50)


if __name__ == "__main__":
    main()
