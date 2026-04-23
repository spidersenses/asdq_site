import numpy as np

import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
import time

from src.constants import my_colors, cqmap


N = 39

class __AsdqChartMaker__:

    def __init__(self):
        pass

    def __get_colors(self) -> list[str]:
        output = []
        for c, k in zip(my_colors, cqmap):
            output.extend([c]*len(cqmap[k]))
        return output

    def __prepare_input(self) -> list[str]:
        self.chart_width = 2*np.pi/N
        self.theta = np.array(np.linspace(0, 2*np.pi, num=N, endpoint=False)) # angles
        self.y_axis = [1,2,3,4,5]
        colors: list = self.__get_colors()
        return colors

    def __plot_data(self, scores, colors):
        print("scores", scores)
        print("colors", colors)
        fig, ax = plt.subplots(figsize=(7,7), subplot_kw={'projection': 'polar'})
        ax.bar(
            x=self.theta,
            height=scores, 
            width=self.chart_width,
            color=colors
            )

        ax.set_yticks(self.y_axis)
        ax.set_yticklabels([])
        ax.yaxis.grid(True, linestyle='dashed')
        ax.xaxis.grid(False)
        ax.set_xticks([])
        ax.spines['polar'].set_visible(False)
        ax.set_theta_offset(np.pi/2) # type: ignore
        ax.set_theta_direction(-1) #type: ignore

        self.__set_legend()

        return fig
    
    def __set_legend(self):
        labels = list(cqmap)
        handles = [plt.Rectangle((0,0), 1, 1, color=my_colors[i]) for i in range(len(my_colors))] #type: ignore
        plt.legend(handles, labels, loc='lower right', prop={'size':5})
    
    def __save_image(self, fig):
        file_name = f"chart_{int(time.time())}.png"
        file_path = f"static/{file_name}"
        fig.savefig(file_path, dpi=300, bbox_inches='tight')
        return file_name


    def create_chart(self, scores: list):
        colors = self.__prepare_input()
        figure = self.__plot_data(scores, colors)
        file_name = self.__save_image(fig=figure)
        
        #close plot
        plt.close()

        return file_name

AsdqChart = __AsdqChartMaker__()