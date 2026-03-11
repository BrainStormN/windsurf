#!/usr/bin/env python3
"""
0CORE GAMIFIED UI - Hearts of Life System
Video game style skill acquisition and progress
"""

import json
import time
import random
from pathlib import Path
from flask import Flask, render_template_string, jsonify
import math

class GamifiedUISystem:
    def __init__(self):
        self.app = Flask(__name__)
        self.workspace = Path(__file__).parent
        
        # Game state
        self.game_state = {
            'player_level': 1,
            'experience_points': 0,
            'skill_points': 0,
            'hearts': 3,  # Lives/health
            'max_hearts': 5,
            'skills_unlocked': [],
            'achievements': [],
            'current_quest': 'Welcome to 0CORE',
            'quest_progress': 0,
            'combo_multiplier': 1,
            'streak_count': 0
        }
        
        # Skills system
        self.skills = {
            'transcription_master': {
                'name': 'Transcription Master',
                'description': 'Orchestrate multiple transcription engines',
                'cost': 1,
                'level_required': 1,
                'icon': '🎙️',
                'color': '#FF6B6B'
            },
            'nlp_analyst': {
                'name': 'NLP Analyst',
                'description': 'Analyze text with natural language processing',
                'cost': 2,
                'level_required': 2,
                'icon': '🧠',
                'color': '#4ECDC4'
            },
            'workflow_orchestrator': {
                'name': 'Workflow Orchestrator',
                'description': 'Create and manage N8N workflows',
                'cost': 3,
                'level_required': 3,
                'icon': '🔄',
                'color': '#45B7D1'
            },
            'comfyui_artist': {
                'name': 'ComfyUI Artist',
                'description': 'Create AI-generated art and video',
                'cost': 2,
                'level_required': 2,
                'icon': '🎨',
                'color': '#9B59B6'
            },
            'data_architect': {
                'name': 'Data Architect',
                'description': 'Design and build data systems',
                'cost': 4,
                'level_required': 4,
                'icon': '🏗️',
                'color': '#10B981'
            },
            'agent_coordinator': {
                'name': 'Agent Coordinator',
                'description': 'Coordinate multiple AI agents',
                'cost': 5,
                'level_required': 5,
                'icon': '🤖',
                'color': '#8B5CF6'
            },
            'youtube_processor': {
                'name': 'YouTube Processor',
                'description': 'Process YouTube content automatically',
                'cost': 2,
                'level_required': 2,
                'icon': '📥',
                'color': '#EF4444'
            },
            'math_wizard': {
                'name': 'Math Wizard',
                'description': 'Advanced mathematical computations',
                'cost': 3,
                'level_required': 3,
                'icon': '🔢',
                'color': '#F59E0B'
            },
            'research_scholar': {
                'name': 'Research Scholar',
                'description': 'Deep research and analysis',
                'cost': 4,
                'level_required': 4,
                'icon': '📚',
                'color': '#84CC16'
            },
            'automation_expert': {
                'name': 'Automation Expert',
                'description': 'Master automation systems',
                'cost': 5,
                'level_required': 5,
                'icon': '⚡',
                'color': '#6366F1'
            }
        }
        
        # Quests system
        self.quests = {
            'Welcome to 0CORE': {
                'description': 'Start your journey into AI orchestration',
                'reward_xp': 10,
                'reward_sp': 1,
                'completion_text': 'You\'ve taken your first step into the world of AI!'
            },
            'First Transcription': {
                'description': 'Complete your first transcription',
                'reward_xp': 25,
                'reward_sp': 2,
                'completion_text': 'Transcription Master skill acquired!'
            },
            'Workflow Builder': {
                'description': 'Create your first N8N workflow',
                'reward_xp': 50,
                'reward_sp': 3,
                'completion_text': 'You\'re becoming a Workflow Orchestrator!'
            },
            'Multi-Engine Mastery': {
                'description': 'Use 3 different transcription engines',
                'reward_xp': 100,
                'reward_sp': 5,
                'completion_text': 'You\'ve mastered the art of multi-engine processing!'
            },
            'Agent Symphony': {
                'description': 'Coordinate 5 different AI agents',
                'reward_xp': 200,
                'reward_sp': 10,
                'completion_text': 'You\'re conducting an AI symphony!'
            },
            'YouTube Content Empire': {
                'description': 'Process 10 YouTube videos',
                'reward_xp': 150,
                'reward_sp': 8,
                'completion_text': 'Your YouTube empire is growing!'
            },
            'ComfyUI Art Gallery': {
                'description': 'Create 5 AI-generated artworks',
                'reward_xp': 75,
                'reward_sp': 4,
                'completion_text': 'Your art gallery is impressive!'
            },
            'Data Kingdom': {
                'description': 'Organize 1000 files',
                'reward_xp': 300,
                'reward_sp': 15,
                'completion_text': 'You\'ve built a data kingdom!'
            },
            'Automation Overlord': {
                'description': 'Automate 10 different processes',
                'reward_xp': 500,
                'reward_sp': 25,
                'completion_text': 'You\'ve become an Automation Overlord!'
            },
            '0CORE Legend': {
                'description': 'Reach level 10 and unlock all skills',
                'reward_xp': 1000,
                'reward_sp': 50,
                'completion_text': 'You are now a 0CORE Legend!'
            }
        }
        
        # Achievements
        self.achievements = {
            'first_blood': {
                'name': 'First Blood',
                'description': 'Complete your first action',
                'icon': '🎯',
                'unlocked': False
            },
            'combo_master': {
                'name': 'Combo Master',
                'description': 'Achieve 10x combo multiplier',
                'icon': '🔥',
                'unlocked': False
            },
            'speed_demon': {
                'name': 'Speed Demon',
                'description': 'Complete 5 actions in 1 minute',
                'icon': '⚡',
                'unlocked': False
            },
            'perfectionist': {
                'name': 'Perfectionist',
                'description': 'Complete 10 quests without failing',
                'icon': '💎',
                'unlocked': False
            },
            'explorer': {
                'name': 'Explorer',
                'description': 'Try all available skills',
                'icon': '🗺️',
                'unlocked': False
            },
            'legendary': {
                'name': 'Legendary',
                'description': 'Reach maximum level',
                'icon': '👑',
                'unlocked': False
            }
        }
        
        self.setup_routes()
        self.start_game_loop()
    
    def setup_routes(self):
        """Setup Flask routes"""
        
        @self.app.route('/')
        def main_ui():
            return render_template_string(self.get_gamified_html())
        
        @self.app.route('/api/game_state')
        def get_game_state():
            return jsonify(self.game_state)
        
        @self.app.route('/api/unlock_skill/<skill_name>')
        def unlock_skill(skill_name):
            if skill_name in self.skills:
                skill = self.skills[skill_name]
                if (self.game_state['skill_points'] >= skill['cost'] and 
                    self.game_state['player_level'] >= skill['level_required'] and
                    skill_name not in self.game_state['skills_unlocked']):
                    
                    self.game_state['skills_unlocked'].append(skill_name)
                    self.game_state['skill_points'] -= skill['cost']
                    self.game_state['experience_points'] += 50
                    
                    return jsonify({
                        'success': True,
                        'skill': skill,
                        'message': f'Skill unlocked: {skill["name"]}!'
                    })
            
            return jsonify({'success': False, 'message': 'Cannot unlock skill'})
        
        @self.app.route('/api/complete_quest')
        def complete_quest():
            quest_name = self.game_state['current_quest']
            if quest_name in self.quests:
                quest = self.quests[quest_name]
                
                self.game_state['experience_points'] += quest['reward_xp']
                self.game_state['skill_points'] += quest['reward_sp']
                self.game_state['quest_progress'] = 100
                
                # Level up check
                new_level = self.calculate_level(self.game_state['experience_points'])
                if new_level > self.game_state['player_level']:
                    self.game_state['player_level'] = new_level
                    self.game_state['hearts'] = min(self.game_state['hearts'] + 1, self.game_state['max_hearts'])
                
                # Check achievements
                self.check_achievements()
                
                return jsonify({
                    'success': True,
                    'quest': quest,
                    'new_level': new_level
                })
            
            return jsonify({'success': False})
        
        @self.app.route('/api/take_damage')
        def take_damage():
            if self.game_state['hearts'] > 0:
                self.game_state['hearts'] -= 1
                self.game_state['combo_multiplier'] = 1
                self.game_state['streak_count'] = 0
                
                return jsonify({
                    'hearts': self.game_state['hearts'],
                    'message': 'Ouch! Be careful!'
                })
            
            return jsonify({'game_over': True})
        
        @self.app.route('/api/perform_action')
        def perform_action():
            # Random action success/failure
            success = random.random() > 0.2  # 80% success rate
            
            if success:
                self.game_state['experience_points'] += 10 * self.game_state['combo_multiplier']
                self.game_state['combo_multiplier'] = min(self.game_state['combo_multiplier'] + 1, 10)
                self.game_state['streak_count'] += 1
                
                message = f'Action successful! Combo x{self.game_state["combo_multiplier"]}'
            else:
                self.game_state['combo_multiplier'] = 1
                self.game_state['streak_count'] = 0
                message = 'Action failed! Combo reset!'
            
            return jsonify({
                'success': success,
                'message': message,
                'combo': self.game_state['combo_multiplier'],
                'xp': self.game_state['experience_points']
            })
    
    def calculate_level(self, xp):
        """Calculate level from experience points"""
        return min(10, 1 + int(xp / 100))
    
    def check_achievements(self):
        """Check and unlock achievements"""
        
        # First blood - complete first action
        if self.game_state['experience_points'] >= 10:
            self.unlock_achievement('first_blood')
        
        # Combo master - achieve 10x combo
        if self.game_state['combo_multiplier'] >= 10:
            self.unlock_achievement('combo_master')
        
        # Speed demon - 5 actions in 1 minute (simulated)
        if self.game_state['streak_count'] >= 5:
            self.unlock_achievement('speed_demon')
        
        # Perfectionist - 10 quests without failing
        if len([q for q in self.quests.values() if self.game_state['experience_points'] >= q['reward_xp']]) >= 10:
            self.unlock_achievement('perfectionist')
        
        # Explorer - try all skills
        if len(self.game_state['skills_unlocked']) >= len(self.skills):
            self.unlock_achievement('explorer')
        
        # Legendary - reach max level
        if self.game_state['player_level'] >= 10:
            self.unlock_achievement('legendary')
    
    def unlock_achievement(self, achievement_id):
        """Unlock an achievement"""
        if achievement_id in self.achievements:
            self.achievements[achievement_id]['unlocked'] = True
            self.game_state['achievements'].append(achievement_id)
            self.game_state['experience_points'] += 100
    
    def get_gamified_html(self):
        """Generate gamified UI HTML"""
        
        return f'''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>◯ 0CORE - GAMIFIED INTERFACE</title>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js"></script>
    <style>
        :root {{
            --primary: #09090b;
            --accent: #D92323;
            --secondary: #00d4ff;
            --success: #10B981;
            --warning: #F59E0B;
            --danger: #EF4444;
            --white: #ffffff;
            --black: #000000;
        }}
        
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', system-ui, sans-serif;
            background: linear-gradient(135deg, var(--primary) 0%, #1a1a1a 100%);
            color: var(--white);
            min-height: 100vh;
            overflow-x: hidden;
            position: relative;
        }}
        
        /* Game UI Layout */
        .game-container {{
            display: grid;
            grid-template-areas: 
                "header header header"
                "stats skills hearts"
                "quest quest quest"
                "achievements achievements achievements";
            grid-template-columns: 1fr 2fr 1fr;
            grid-template-rows: auto 1fr auto 1fr;
            gap: 20px;
            padding: 20px;
            min-height: 100vh;
        }}
        
        /* Header */
        .header {{
            grid-area: header;
            text-align: center;
            padding: 20px;
            background: rgba(255, 255, 255, 0.05);
            border: 3px solid var(--accent);
            box-shadow: 8px 8px 0px var(--black);
        }}
        
        .game-title {{
            font-size: clamp(2rem, 5vw, 3rem);
            font-weight: 900;
            color: var(--accent);
            text-transform: uppercase;
            letter-spacing: -0.05em;
            margin-bottom: 10px;
        }}
        
        .player-info {{
            display: flex;
            justify-content: space-around;
            align-items: center;
            margin-top: 20px;
        }}
        
        .level-display {{
            font-size: 1.5rem;
            font-weight: bold;
            color: var(--secondary);
        }}
        
        .xp-display {{
            font-size: 1.2rem;
            color: var(--warning);
        }}
        
        .sp-display {{
            font-size: 1.2rem;
            color: var(--success);
        }}
        
        /* Stats Panel */
        .stats {{
            grid-area: stats;
            background: rgba(255, 255, 255, 0.05);
            border: 3px solid var(--secondary);
            box-shadow: 6px 6px 0px var(--black);
            padding: 20px;
            transform: rotate(-1deg);
        }}
        
        .stat-item {{
            margin-bottom: 15px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        
        .stat-label {{
            font-size: 1rem;
            color: var(--white);
            opacity: 0.8;
        }}
        
        .stat-value {{
            font-size: 1.5rem;
            font-weight: bold;
            color: var(--secondary);
        }}
        
        /* Hearts System */
        .hearts {{
            grid-area: hearts;
            background: rgba(255, 255, 255, 0.05);
            border: 3px solid var(--danger);
            box-shadow: 6px 6px 0px var(--black);
            padding: 20px;
            transform: rotate(1deg);
        }}
        
        .hearts-container {{
            display: flex;
            gap: 10px;
            justify-content: center;
            margin-bottom: 20px;
        }}
        
        .heart {{
            font-size: 2rem;
            cursor: pointer;
            transition: all 0.3s ease;
            filter: grayscale(0%);
        }}
        
        .heart.lost {{
            filter: grayscale(100%);
            opacity: 0.3;
            transform: scale(0.8);
        }}
        
        .heart:hover {{
            transform: scale(1.2);
            filter: drop-shadow(0 0 10px var(--accent));
        }}
        
        .hearts-label {{
            text-align: center;
            font-size: 1.2rem;
            color: var(--danger);
            font-weight: bold;
        }}
        
        /* Skills Grid */
        .skills {{
            grid-area: skills;
            background: rgba(255, 255, 255, 0.05);
            border: 3px solid var(--success);
            box-shadow: 6px 6px 0px var(--black);
            padding: 20px;
            overflow-y: auto;
            max-height: 400px;
        }}
        
        .skills-title {{
            font-size: 1.5rem;
            font-weight: bold;
            color: var(--success);
            margin-bottom: 20px;
            text-align: center;
        }}
        
        .skills-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
        }}
        
        .skill-card {{
            background: rgba(255, 255, 255, 0.1);
            border: 2px solid var(--black);
            padding: 15px;
            cursor: pointer;
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
        }}
        
        .skill-card.unlocked {{
            border-color: var(--success);
            background: rgba(16, 185, 129, 0.2);
        }}
        
        .skill-card.locked {{
            opacity: 0.6;
            filter: grayscale(80%);
        }}
        
        .skill-card:hover {{
            transform: translateY(-5px) scale(1.05);
            box-shadow: 8px 8px 0px var(--black);
        }}
        
        .skill-icon {{
            font-size: 2rem;
            margin-bottom: 10px;
            display: block;
            text-align: center;
        }}
        
        .skill-name {{
            font-weight: bold;
            font-size: 1rem;
            margin-bottom: 5px;
            color: var(--white);
        }}
        
        .skill-cost {{
            font-size: 0.9rem;
            color: var(--warning);
            margin-bottom: 5px;
        }}
        
        .skill-desc {{
            font-size: 0.8rem;
            color: var(--white);
            opacity: 0.8;
        }}
        
        /* Quest Panel */
        .quest {{
            grid-area: quest;
            background: rgba(255, 255, 255, 0.05);
            border: 3px solid var(--warning);
            box-shadow: 6px 6px 0px var(--black);
            padding: 20px;
            transform: rotate(-1deg);
        }}
        
        .quest-title {{
            font-size: 1.5rem;
            font-weight: bold;
            color: var(--warning);
            margin-bottom: 15px;
        }}
        
        .quest-description {{
            font-size: 1rem;
            margin-bottom: 20px;
            line-height: 1.5;
        }}
        
        .quest-progress {{
            background: var(--black);
            height: 30px;
            border-radius: 15px;
            overflow: hidden;
            margin-bottom: 15px;
            position: relative;
        }}
        
        .quest-progress-fill {{
            height: 100%;
            background: linear-gradient(90deg, var(--warning), var(--accent));
            width: 0%;
            transition: width 0.5s ease;
            position: relative;
        }}
        
        .quest-progress-fill::after {{
            content: "";
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
            animation: shimmer 2s infinite;
        }}
        
        @keyframes shimmer {{
            0% {{ transform: translateX(-100%); }}
            100% {{ transform: translateX(100%); }}
        }}
        
        .quest-rewards {{
            display: flex;
            justify-content: space-around;
            font-size: 0.9rem;
        }}
        
        .reward {{
            text-align: center;
        }}
        
        .reward-xp {{
            color: var(--warning);
        }}
        
        .reward-sp {{
            color: var(--success);
        }}
        
        /* Achievements */
        .achievements {{
            grid-area: achievements;
            background: rgba(255, 255, 255, 0.05);
            border: 3px solid var(--secondary);
            box-shadow: 6px 6px 0px var(--black);
            padding: 20px;
            overflow-y: auto;
            max-height: 400px;
        }}
        
        .achievements-title {{
            font-size: 1.5rem;
            font-weight: bold;
            color: var(--secondary);
            margin-bottom: 20px;
            text-align: center;
        }}
        
        .achievements-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
        }}
        
        .achievement-card {{
            background: rgba(255, 255, 255, 0.1);
            border: 2px solid var(--black);
            padding: 15px;
            text-align: center;
            transition: all 0.3s ease;
        }}
        
        .achievement-card.unlocked {{
            border-color: var(--secondary);
            background: rgba(0, 212, 255, 0.2);
        }}
        
        .achievement-card.locked {{
            opacity: 0.4;
            filter: grayscale(100%);
        }}
        
        .achievement-icon {{
            font-size: 2rem;
            margin-bottom: 10px;
            display: block;
        }}
        
        .achievement-name {{
            font-weight: bold;
            font-size: 0.9rem;
            margin-bottom: 5px;
            color: var(--white);
        }}
        
        .achievement-desc {{
            font-size: 0.7rem;
            color: var(--white);
            opacity: 0.8;
        }}
        
        /* Floating Elements */
        .floating-hearts {{
            position: fixed;
            font-size: 1rem;
            pointer-events: none;
            z-index: 1000;
            animation: float-up 3s ease-out forwards;
        }}
        
        @keyframes float-up {{
            0% {{
                opacity: 1;
                transform: translateY(0) scale(1);
            }}
            100% {{
                opacity: 0;
                transform: translateY(-100px) scale(1.5);
            }}
        }}
        
        /* Combo Multiplier */
        .combo-display {{
            position: fixed;
            top: 20px;
            right: 20px;
            background: var(--accent);
            color: var(--white);
            padding: 15px 25px;
            border-radius: 10px;
            font-size: 1.5rem;
            font-weight: bold;
            z-index: 1000;
            transform: scale(0);
            transition: transform 0.3s ease;
        }}
        
        .combo-display.active {{
            transform: scale(1);
            animation: pulse 0.5s ease-in-out infinite;
        }}
        
        @keyframes pulse {{
            0%, 100% {{ transform: scale(1); }}
            50% {{ transform: scale(1.1); }}
        }}
        
        /* Level Up Animation */
        .level-up-notification {{
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            background: var(--success);
            color: var(--white);
            padding: 30px 50px;
            border-radius: 20px;
            font-size: 2rem;
            font-weight: bold;
            z-index: 2000;
            display: none;
        }}
        
        /* Responsive */
        @media (max-width: 1024px) {{
            .game-container {{
                grid-template-areas: 
                    "header header header"
                    "stats stats stats"
                    "hearts hearts hearts"
                    "skills skills skills"
                    "quest quest quest"
                    "achievements achievements achievements";
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <div class="game-container">
        <!-- Header -->
        <div class="header">
            <h1 class="game-title">◯ 0CORE ADVENTURE</h1>
            <div class="player-info">
                <div class="level-display">Level <span id="player-level">1</span></div>
                <div class="xp-display">XP: <span id="player-xp">0</span></div>
                <div class="sp-display">SP: <span id="player-sp">0</span></div>
            </div>
        </div>
        
        <!-- Stats Panel -->
        <div class="stats">
            <div class="stat-item">
                <span class="stat-label">Experience</span>
                <span class="stat-value" id="stat-xp">0</span>
            </div>
            <div class="stat-item">
                <span class="stat-label">Skill Points</span>
                <span class="stat-value" id="stat-sp">0</span>
            </div>
            <div class="stat-item">
                <span class="stat-label">Combo</span>
                <span class="stat-value" id="stat-combo">x1</span>
            </div>
            <div class="stat-item">
                <span class="stat-label">Streak</span>
                <span class="stat-value" id="stat-streak">0</span>
            </div>
        </div>
        
        <!-- Hearts System -->
        <div class="hearts">
            <div class="hearts-container" id="hearts-container">
                <!-- Hearts will be dynamically generated -->
            </div>
            <div class="hearts-label">LIVES REMAINING</div>
        </div>
        
        <!-- Skills Grid -->
        <div class="skills">
            <h2 class="skills-title">SKILLS</h2>
            <div class="skills-grid" id="skills-grid">
                <!-- Skills will be dynamically generated -->
            </div>
        </div>
        
        <!-- Quest Panel -->
        <div class="quest">
            <h2 class="quest-title">CURRENT QUEST</h2>
            <div class="quest-description" id="quest-description">Loading quest...</div>
            <div class="quest-progress">
                <div class="quest-progress-fill" id="quest-progress"></div>
            </div>
            <div class="quest-rewards">
                <div class="reward">
                    <div class="reward-xp">🏆 XP: <span id="quest-xp">0</span></div>
                </div>
                <div class="reward">
                    <div class="reward-sp">⭐ SP: <span id="quest-sp">0</span></div>
                </div>
            </div>
        </div>
        
        <!-- Achievements -->
        <div class="achievements">
            <h2 class="achievements-title">ACHIEVEMENTS</h2>
            <div class="achievements-grid" id="achievements-grid">
                <!-- Achievements will be dynamically generated -->
            </div>
        </div>
    </div>
    
    <!-- Combo Display -->
    <div class="combo-display" id="combo-display">
        COMBO x<span id="combo-multiplier">1</span>
    </div>
    
    <!-- Level Up Notification -->
    <div class="level-up-notification" id="level-up-notification">
        LEVEL UP!
    </div>
    
    <script>
        // Game State Management
        let gameState = {{
            playerLevel: 1,
            experiencePoints: 0,
            skillPoints: 0,
            hearts: 3,
            maxHearts: 5,
            skillsUnlocked: [],
            achievements: [],
            currentQuest: 'Welcome to 0CORE',
            questProgress: 0,
            comboMultiplier: 1,
            streakCount: 0
        }};
        
        // Skills Data
        const skills = {json.dumps(self.skills)};
        const quests = {json.dumps(self.quests)};
        const achievements = {json.dumps(self.achievements)};
        
        // Initialize UI
        function initializeUI() {{
            updateHearts();
            updateSkills();
            updateQuest();
            updateAchievements();
            updateStats();
        }}
        
        // Update Hearts Display
        function updateHearts() {{
            const container = document.getElementById('hearts-container');
            container.innerHTML = '';
            
            for (let i = 0; i < gameState.maxHearts; i++) {{
                const heart = document.createElement('div');
                heart.className = 'heart';
                heart.innerHTML = '❤️';
                
                if (i >= gameState.hearts) {{
                    heart.classList.add('lost');
                }}
                
                heart.onclick = () => takeDamage();
                container.appendChild(heart);
            }}
        }}
        
        // Update Skills Display
        function updateSkills() {{
            const grid = document.getElementById('skills-grid');
            grid.innerHTML = '';
            
            Object.entries(skills).forEach(([key, skill]) => {{
                const card = document.createElement('div');
                card.className = 'skill-card';
                
                if (gameState.skillsUnlocked.includes(key)) {{
                    card.classList.add('unlocked');
                }} else {{
                    card.classList.add('locked');
                }}
                
                card.innerHTML = `
                    <div class="skill-icon">${{skill.icon}}</div>
                    <div class="skill-name">${{skill.name}}</div>
                    <div class="skill-cost">Cost: ${{skill.cost}} SP</div>
                    <div class="skill-desc">${{skill.description}}</div>
                `;
                
                card.onclick = () => unlockSkill(key);
                grid.appendChild(card);
            }});
        }}
        
        // Update Quest Display
        function updateQuest() {{
            const quest = quests[gameState.currentQuest];
            document.getElementById('quest-description').textContent = quest.description;
            document.getElementById('quest-xp').textContent = quest.reward_xp;
            document.getElementById('quest-sp').textContent = quest.reward_sp;
            document.getElementById('quest-progress').style.width = gameState.questProgress + '%';
        }}
        
        // Update Achievements Display
        function updateAchievements() {{
            const grid = document.getElementById('achievements-grid');
            grid.innerHTML = '';
            
            Object.entries(achievements).forEach(([key, achievement]) => {{
                const card = document.createElement('div');
                card.className = 'achievement-card';
                
                if (gameState.achievements.includes(key)) {{
                    card.classList.add('unlocked');
                }} else {{
                    card.classList.add('locked');
                }}
                
                card.innerHTML = `
                    <div class="achievement-icon">${{achievement.icon}}</div>
                    <div class="achievement-name">${{achievement.name}}</div>
                    <div class="achievement-desc">${{achievement.description}}</div>
                `;
                
                grid.appendChild(card);
            }});
        }}
        
        // Update Stats Display
        function updateStats() {{
            document.getElementById('player-level').textContent = gameState.playerLevel;
            document.getElementById('player-xp').textContent = gameState.experiencePoints;
            document.getElementById('player-sp').textContent = gameState.skillPoints;
            document.getElementById('stat-xp').textContent = gameState.experiencePoints;
            document.getElementById('stat-sp').textContent = gameState.skillPoints;
            document.getElementById('stat-combo').textContent = 'x' + gameState.comboMultiplier;
            document.getElementById('stat-streak').textContent = gameState.streakCount;
            document.getElementById('combo-multiplier').textContent = gameState.comboMultiplier;
        }}
        
        // Game Actions
        async function unlockSkill(skillName) {{
            try {{
                const response = await fetch(`/api/unlock_skill/${{skillName}}`);
                const result = await response.json();
                
                if (result.success) {{
                    gameState.skillsUnlocked.push(skillName);
                    gameState.skillPoints -= result.skill.cost;
                    gameState.experiencePoints += 50;
                    
                    showFloatingHeart('+1 SKILL');
                    updateUI();
                    showNotification(`Skill unlocked: ${{result.skill.name}}!`);
                }} else {{
                    showNotification(result.message);
                }}
            }} catch (error) {{
                console.error('Failed to unlock skill:', error);
            }}
        }}
        
        async function completeQuest() {{
            try {{
                const response = await fetch('/api/complete_quest');
                const result = await response.json();
                
                if (result.success) {{
                    if (result.new_level > gameState.playerLevel) {{
                        showLevelUp();
                    }}
                    
                    showNotification(result.quest.completion_text);
                    updateUI();
                }}
            }} catch (error) {{
                console.error('Failed to complete quest:', error);
            }}
        }}
        
        async function takeDamage() {{
            if (gameState.hearts <= 0) return;
            
            try {{
                const response = await fetch('/api/take_damage');
                const result = await response.json();
                
                if (!result.game_over) {{
                    gameState.hearts = result.hearts;
                    gameState.comboMultiplier = 1;
                    gameState.streakCount = 0;
                    
                    showFloatingHeart('-1 ❤️');
                    updateUI();
                    showNotification(result.message);
                }} else {{
                    showGameOver();
                }}
            }} catch (error) {{
                console.error('Failed to take damage:', error);
            }}
        }}
        
        async function performAction() {{
            try {{
                const response = await fetch('/api/perform_action');
                const result = await response.json();
                
                gameState.experiencePoints = result.xp;
                gameState.comboMultiplier = result.combo;
                gameState.streakCount = result.streak;
                
                updateUI();
                showNotification(result.message);
                
                if (result.combo > 1) {{
                    document.getElementById('combo-display').classList.add('active');
                    setTimeout(() => {{
                        document.getElementById('combo-display').classList.remove('active');
                    }}, 2000);
                }}
            }} catch (error) {{
                console.error('Failed to perform action:', error);
            }}
        }}
        
        // UI Effects
        function showFloatingHeart(text) {{
            const heart = document.createElement('div');
            heart.className = 'floating-hearts';
            heart.textContent = text;
            heart.style.left = Math.random() * window.innerWidth + 'px';
            heart.style.top = Math.random() * window.innerHeight + 'px';
            
            document.body.appendChild(heart);
            
            setTimeout(() => {{
                heart.remove();
            }}, 3000);
        }}
        
        function showNotification(message) {{
            const notification = document.createElement('div');
            notification.style.cssText = `
                position: fixed;
                top: 20px;
                left: 50%;
                transform: translateX(-50%);
                background: var(--accent);
                color: white;
                padding: 15px 25px;
                border-radius: 10px;
                font-weight: bold;
                z-index: 1500;
                animation: slideDown 0.5s ease-out;
            `;
            notification.textContent = message;
            
            document.body.appendChild(notification);
            
            setTimeout(() => {{
                notification.remove();
            }}, 3000);
        }}
        
        function showLevelUp() {{
            const notification = document.getElementById('level-up-notification');
            notification.style.display = 'block';
            
            gsap.fromTo(notification, {{
                scale: {{0: 0.5, 1: 1.2}},
                duration: 1,
                ease: "power2.out"
            }});
            
            setTimeout(() => {{
                notification.style.display = 'none';
            }}, 2000);
        }}
        
        function showGameOver() {{
            showNotification('Game Over! Refresh to restart.');
            gameState.hearts = 0;
            updateUI();
        }}
        
        function updateUI() {{
            updateHearts();
            updateSkills();
            updateQuest();
            updateAchievements();
            updateStats();
        }}
        
        // Load Game State
        async function loadGameState() {{
            try {{
                const response = await fetch('/api/game_state');
                gameState = await response.json();
                updateUI();
            }} catch (error) {{
                console.error('Failed to load game state:', error);
            }}
        }}
        
        // Auto-save and update
        function startGameLoop() {{
            // Simulate quest progress
            setInterval(() => {{
                if (gameState.questProgress < 100) {{
                    gameState.questProgress = Math.min(100, gameState.questProgress + 5);
                    updateQuest();
                }}
            }}, 2000);
            
            // Random events
            setInterval(() => {{
                if (Math.random() > 0.7) {{
                    performAction();
                }}
            }}, 5000);
        }}
        
        // Keyboard shortcuts
        document.addEventListener('keydown', (e) => {{
            switch(e.key) {{
                case ' ':
                    performAction();
                    break;
                case 'Enter':
                    completeQuest();
                    break;
                case 'h':
                    takeDamage();
                    break;
            }}
        }});
        
        // Initialize
        document.addEventListener('DOMContentLoaded', () => {{
            loadGameState();
            startGameLoop();
            
            // GSAP Animations
            gsap.from(".game-title", {{
                duration: 1,
                y: -50,
                opacity: 0,
                ease: "power3.out"
            }});
            
            gsap.from(".stats, .hearts, .skills, .quest, .achievements", {{
                duration: 0.8,
                y: 50,
                opacity: 0,
                stagger: 0.1,
                ease: "power2.out"
            }});
        }});
        
        // Add CSS animation
        const style = document.createElement('style');
        style.textContent = `
            @keyframes slideDown {{
                from {{ transform: translate(-50%, -100%); opacity: 0; }}
                to {{ transform: translate(-50%, 0); opacity: 1; }}
            }}
        `;
        document.head.appendChild(style);
    </script>
</body>
</html>
        '''
    
    def start_game_loop(self):
        """Start background game loop"""
        def game_update():
            while True:
                # Simulate gradual quest progress
                if self.game_state['quest_progress'] < 100:
                    self.game_state['quest_progress'] = min(100, self.game_state['quest_progress'] + 2)
                
                # Random skill point gains
                if random.random() > 0.8:
                    self.game_state['skill_points'] += 1
                    self.game_state['experience_points'] += 10
                
                time.sleep(3)
        
        thread = threading.Thread(target=game_update, daemon=True)
        thread.start()
    
    def start_gamified_ui(self):
        """Start the gamified interface"""
        print("🎮 STARTING 0CORE GAMIFIED INTERFACE")
        print("=" * 50)
        print("🎯 Features:")
        print("  - Hearts of life system (video game style)")
        print("  - Skill acquisition and progression")
        print("  - Quest system with rewards")
        print("  - Achievement hunting")
        print("  - Combo multiplier system")
        print("  - Level progression")
        print("  - XP and skill points")
        print()
        print("🎮 Controls:")
        print("  - SPACE: Perform action")
        print("  - ENTER: Complete quest")
        print("  - H: Take damage (lose heart)")
        print("  - Click skills to unlock")
        print("  - Click hearts to lose life")
        print()
        print("🌐 Opening at: http://localhost:5001")
        print("🎮 HAVE FUN WITH YOUR NEW SKILLS!")
        print()
        self.app.run(host='0.0.0.0', port=5001, debug=False)

def main():
    gamified_ui = GamifiedUISystem()
    gamified_ui.start_gamified_ui()

if __name__ == "__main__":
    main()
