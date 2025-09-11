import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from modules.data import InsuranceData

class Target:
    '''
    '''

    def __init__(self):
        '''
        '''
        self.data = InsuranceData().get_data()

    def plot_target(self):
        '''
        '''
        # Criando o gráfico
        sns.set_theme(style="whitegrid", palette="pastel")
        ax = sns.countplot(data=self.data, x='target')
        n_total_obs = self.data.shape[0]

        # Personalizando o gráfico com Matplotlib
        #título
        plt.title("Auto Insurance Claim Distribution")

        # Formatando os números do eixo Y
        ax.get_yaxis().set_major_formatter(plt.FuncFormatter(lambda x, p: format(int(x), ',')))

        #preenchimento das barras com as percentagens
        for p in ax.patches:
            percentage = '{:.2f}%'.format(100 * p.get_height()/n_total_obs)
            x = p.get_x() + p.get_width() / 2.
            y = p.get_height()/2
            ax.annotate(percentage, (x, y), ha='center', va='center', xytext=(0, 0), textcoords='offset points')

        return plt.show()
