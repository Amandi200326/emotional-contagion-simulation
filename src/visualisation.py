import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

class Visualisation:
    def __init__(self, world):
        self.world = world
        
        # Sleek Dark theme setup
        plt.style.use('dark_background')
        
        # Create a modern dashboard grid
        self.fig = plt.figure(figsize=(16, 9), facecolor='#0d1117')
        
        # Grid layout allocation: World map (left), Analytics (right)
        self.ax_world = plt.subplot2grid((3, 3), (0, 0), rowspan=3, colspan=2)
        self.ax_graph = plt.subplot2grid((3, 3), (0, 2), rowspan=2, colspan=1)
        self.ax_timeline = plt.subplot2grid((3, 3), (2, 2), rowspan=1, colspan=1)
        
        self._setup_axes()

    def _setup_axes(self):
        # Setup World Grid
        self.ax_world.set_facecolor('#161b22')
        self.ax_world.set_xlim(-1, self.world.width)
        self.ax_world.set_ylim(-1, self.world.height)
        self.ax_world.set_xticks(range(0, self.world.width, 5))
        self.ax_world.set_yticks(range(0, self.world.height, 5))
        self.ax_world.grid(True, color='#21262d', linestyle='-', linewidth=0.8)
        
        # Setup Emotion Graph
        self.ax_graph.set_facecolor('#161b22')
        self.ax_graph.set_title("Emotions Over Time", color='#ffffff', fontsize=12, pad=10)
        self.ax_graph.set_ylim(0, 101)
        self.ax_graph.grid(True, color='#21262d', linestyle='--', linewidth=0.5)
        
        # Setup Event Timeline / Status Box
        self.ax_timeline.set_facecolor('#161b22')
        self.ax_timeline.axis('off')

    def draw_world(self):
        self.ax_world.clear()
        self._setup_axes()
        
        self.ax_world.set_title(f"Time Step: {self.world.time_step}", color='#ffffff', fontsize=14, weight='bold')
        
        # 1. Draw Active Environmental Events (Rain/Festival)
        for event in self.world.events:
            if getattr(event, 'active', False) or (hasattr(event, 'timer') and event.timer > 0):
                color = '#ff007f' if 'Festival' in type(event).__name__ else '#00bfff'
                circle = patches.Circle((event.center_x, event.center_y), event.radius, 
                                        color=color, alpha=0.15, zorder=1)
                self.ax_world.add_patch(circle)
                self.ax_world.text(event.center_x, event.center_y + event.radius, type(event).__name__, 
                                   color=color, fontsize=9, ha='center', alpha=0.8)

        # 2. Draw Items (Flowers = Pink Triangle, Benches = Brown Triangle)
        for item in self.world.items:
            if not getattr(item, 'is_collected', False):
                color = '#ff69b4' if 'Flower' in type(item).__name__ else '#d2691e'
                self.ax_world.scatter(item.x, item.y, color=color, marker='^', s=180, edgecolors='#ffffff', linewidths=0.5, zorder=2)

        # 3. Draw Mobile Actors (Queen Rina = Gold Square, Puppy = Orange Square)
        for actor in self.world.actors:
            is_rina = 'QueenRina' in type(actor).__name__
            color = '#ffd700' if is_rina else '#ff8c00'
            label = 'RINA' if is_rina else 'PUP'
            self.ax_world.scatter(actor.x, actor.y, color=color, marker='s', s=350, edgecolors='#ffffff', zorder=3)
            self.ax_world.text(actor.x, actor.y, label, color='#000000', fontsize=8, weight='bold', ha='center', va='center', zorder=4)

        # 4. Draw Peeps (Glow-like Circles)
        for peep in self.world.peeps:
            dominant_color = peep.get_color()
            if dominant_color == 'yellow': color_hex = '#39ff14'  # Radiant Happy
            elif dominant_color == 'blue': color_hex = '#00ffff'  # Cyan Sad
            elif dominant_color == 'purple': color_hex = '#bd00ff' # Neon Purple Scared
            else: color_hex = '#00ff87'  # Neutral
            
            self.ax_world.scatter(peep.x, peep.y, color=color_hex, s=120, edgecolors='#ffffff', linewidths=0.8, alpha=0.9, zorder=5)

    def draw_graphs(self):
        self.ax_graph.clear()
        self._setup_axes()
        
        history = self.world.history
        if not history or 'avg_happiness' not in history or not history['avg_happiness']:
            return
            
        steps = range(len(history['avg_happiness']))
        
        # Plotting values smoothly using world.py keys
        self.ax_graph.plot(steps, history['avg_happiness'], color='#39ff14', label='Happiness', linewidth=2.5)
        self.ax_graph.plot(steps, history['avg_sadness'], color='#00ffff', label='Sadness', linewidth=2.0)
        self.ax_graph.plot(steps, history['avg_fear'], color='#ffb703', label='Fear', linewidth=2.0)
        
        self.ax_graph.set_xlim(0, max(100, len(steps)))
        self.ax_graph.legend(loc='upper right', framealpha=0.3, facecolor='#161b22', edgecolor='none')

    def draw_status_dashboard(self):
        self.ax_timeline.clear()
        self.ax_timeline.axis('off')
        
        history = self.world.history
        
        avg_happy = int(history['avg_happiness'][-1]) if history and 'avg_happiness' in history and history['avg_happiness'] else 50
        avg_sad = int(history['avg_sadness'][-1]) if history and 'avg_sadness' in history and history['avg_sadness'] else 50
        avg_fear = int(history['avg_fear'][-1]) if history and 'avg_fear' in history and history['avg_fear'] else 50
        
        emotions_dict = {'Happy': avg_happy, 'Sad': avg_sad, 'Fear': avg_fear}
        top_emotion = max(emotions_dict, key=emotions_dict.get)
        top_color = '#39ff14' if top_emotion == 'Happy' else ('#00ffff' if top_emotion == 'Sad' else '#ffb703')

        # Text layouts
        self.ax_timeline.text(0.05, 0.85, "Current Population", color='#8b949e', fontsize=11, weight='bold')
        self.ax_timeline.text(0.05, 0.65, f"Happy: {avg_happy}", color='#39ff14', fontsize=10)
        self.ax_timeline.text(0.05, 0.45, f"Sad: {avg_sad}", color='#00ffff', fontsize=10)
        self.ax_timeline.text(0.05, 0.25, f"Fear: {avg_fear}", color='#ffb703', fontsize=10)
        
        self.ax_timeline.text(0.45, 0.85, "Top Emotion", color='#8b949e', fontsize=11, weight='bold')
        self.ax_timeline.text(0.45, 0.50, top_emotion, color=top_color, fontsize=18, weight='bold')
        
        self.ax_timeline.text(0.80, 0.85, "Active Events", color='#8b949e', fontsize=11, weight='bold')
        active_event_str = "None"
        for event in self.world.events:
            if getattr(event, 'active', False) or (hasattr(event, 'timer') and event.timer > 0):
                active_event_str = f"{type(event).__name__[:8]}\nR: {event.radius}\nT: {event.timer}"
                break
        self.ax_timeline.text(0.80, 0.50, active_event_str, color='#ffffff', fontsize=10)

    def animate(self, steps=100):
        plt.ion()
        self.fig.show()
        
        for _ in range(steps):
            if not plt.fignum_exists(self.fig.number):
                break
            self.world.step()
            self.draw_world()
            self.draw_graphs()
            self.draw_status_dashboard()
            
            self.fig.canvas.draw()
            self.fig.canvas.flush_events()
            plt.pause(0.1) # Smooth frame update
            
        plt.ioff()
        plt.show()

    def plot_final(self):
        self.draw_world()
        self.draw_graphs()
        self.draw_status_dashboard()
        import os
        os.makedirs('outputs', exist_ok=True)
        self.fig.savefig('outputs/final_simulation_dashboard.png', dpi=150, facecolor=self.fig.get_facecolor(), edgecolor='none')