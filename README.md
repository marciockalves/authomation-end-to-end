# Testes end-to-end

Este projeto possui os testes automatizados end-to-end.
Seu objetivo é automatizar os testes para garantir a qualidade dos fluxos de trabalho do usuário dentro do nosso sistema.

## Instalação

### Requisitos

O python 3.10 é a versão necessária para executar o projeto.

As demais dependências são instaladas e gerenciadas no makefile do projeto.

### Instalação

Para instalar o projeto, basta executar o comando abaixo:

```commandline
$ make install
```

### Configuração

Algumas configurações mais sensíveis não são geradas automaticamente.
Verifique o arquivo `.secrets.toml` para validar os dados faltantes.
```commandline
$ make copy-envs
```
## Rodando o projeto

Para rodar os testes, basta excutar o comando `run` no make:

```commandline
$ make run
```

Também há a opção de rodar os testes em modo "*headed*", onde uma janela do navegador é aberta e é possível ver os comandos sendo executados na página

```commandline
$ make run_headed
```

Para acompanhar os testes passo a passo, use o comando `debug`

```commandline
$ make debug
```


### Comandos extras

Para gravar as etapas de navegação, é possível usar o `codegen`:

```commandline
$ playwright codegen URL
```

Para executar os testes de forma individual, basta executar o `pytest` com o comando abaixo:

```commandline
$ python -m pytest
```

Para executar o menu shell dos testes segue o comando abaixo:

```commandline
$ make menu
```

### Boas práticas (lembre-se disso antes de subir sua branch)

Isso mantém nosso projeto com ótima aparência e boas práticas!
Use as funcionalidades do `pre-commit` que auxiliará com os ajustes de quebra de linhas, aspas e etc:

```commandline
$ make pre-commit
```

### Acompanhar os testes por interface gráfica usando o WSL2

 - Testado no UBUNTU 18.04 rodando no WSL 2 de um Windows 10
 - Créditos: https://nickymeuleman.netlify.app/blog/gui-on-wsl2-cypress

Tudo que precisamos é de algo que nos possiblite visualizar a interface gráfica do sistema operacional que está rodando no WSL 2, então usaremos uma implementação do [X-server](https://en.wikipedia.org/wiki/X.Org_Server) para isso.

Primeiro, baixe e instale (no windows) o [VcXsrc](https://sourceforge.net/projects/vcxsrv/).
 - Ao executar, permita que o programa acesse "Redes públicas", quando o firewall do Windows solicitar.
 - Escolha as opções "Múltiplas janelas" e "iniciar sem cliente".
 - Nas configurações extras, marque a opção "Desabilitar o controle de acesso"

No Ubuntu, instale algumas dependências necessárias com o seguinte comando:
```bash
sudo apt install libgtk-3-dev libnotify-dev libgconf-2-4 libnss3 libxss1 libasound2
```

Agora precisamos configurar nosso shell.
Adicione o seguinte comando no arquivo de configuração do seu shell (.bashrc, .zshrc...):
```bash
sudo /etc/init.d/dbus start &> /dev/null
# set DISPLAY variable to the IP automatically assigned to WSL2
export DISPLAY=$(cat /etc/resolv.conf | grep nameserver | awk '{print $2; exit;}'):0.0
```
Recarregue as configurações do seu shell executando: ```source ~/.bashrc```, ou ```source ~/.zshrc``` se você utiliza o zsh.
Verifique se a variável ```DISPLAY``` foi configurada corretamente:
```bash
echo $DISPLAY
# deve ser exibido algo como: 172.17.224.1:0.0
```

Finalmente você poderá utilizar os comandos que usufruem de interface gráfica, para acompanhar os testes:
```commandline
$ make run_headed
```

## Estrutura dos projeto

O projeto possui algumas pastas:

- `app`:
Este diretório contém as funcionalidades principais e gerais para o funcionamento interno das automações. Onde controla os menus, comandos e abstrações das bibliotecas afins.
- `assets`:
Este diretório contém arquivos temporários, como os estão no subdiretório ***tmp*** e nas subpastas ***imagens*** e ***videos*** contém as midias da documentação.

- `batches`:
Este diretório contém as funcionalidades e jsons que executam cenários de automação em lote.

- `mappers`:
Este diretório contém as funcionalidades e jsons para a execução, em ***low-code***, dos testes de automações.

- `scenarios`:
Este diretório contém as estruturas de automação dos cenários de testes.

- `screenshots`:
Este diretório contém as os screenshots (prints) das etapas selecionadas em um cenário.

- `evidences`:
Este diretório contém as os screenshots (prints) de evidências dos screenshots.

## Estrutura da automação
A Estrutura de automação se encontra no Diretório ***scenarios***.

Cada automação possui seu próprio diretório.
Dentro dele existem outros 3 diretórios:

- `features`:
Este diretório contém os testes dos fluxos de acordo com o padrão do ***BDD***
- `pages`:
Estas classes representam cada página do sistema, fazendo a ponte entre a estrutura das páginas e as ações possíveis.
Segue o pattern ***Page Object Model***
- `tests`:
Aqui ficam os testes propriamente ditos. Eles processam as etapas listadas nas features e interage com as páginas, fazendo as validações necessárias para testar o fluxo


## Criando novos testes

O fluxo básico para criar novos testes segue mais ou menos a sequência abaixo:
- Crie um arquivo `feature` representando um novo fluxo ou crie um novo cenário caso já exista um arquivo para o fluxo existente
- Crie ou edite o arquivo de testes correspondente, processando as etapas das features
- Caso seja necessário, crie uma nova classe para uma página ou adicione recursos a ela caso seja necessário uma nova interação

# Requisitos técnicos de Sistema

- Deve realizar a clonagem do repositorio: https://github.com/marciockalves/authomation-end-to-end
- No sistema deve estar instalado o Python versão igual ou acima à 3.12
- Deve instalar o gerenciador de pacotes Poetry

# Instalação

Para a instalação dos pacotes, abra o terminal e deverá executar o comando abaixo:

```commandline
$ make install
```

Para a instalação do arquivo .secrets.toml, abra o terminal e deverá executar o comando abaixo:
```commandline
$ make copy-envs
```

# Executando o menu de Testes Automatizados

<p>Abra o terminal e execute o comando make menu. Em seguida aparecerá um menu prompt com a lista de cenários existentes: </p>


<p>Para executar um dos testes da lista, basta digitar o número referente ao cenário que deseja e tecle enter.</p>


<p>O teste será executado, mostrando o caminho completo do arquivo e seu status.</p>



<p>Se ocorrer a execução com sucesso, aparecerá o navegador e realizará a automação do cenário descrito.</p>


# Criação de um novo cenário automatizado

Abra o terminal e execute o comando :

```
$ make new-scenario
```

<p>Exibirá uma informação solicitando o nome da pasta de trabalho onde o cenrário será criado. Digite o nome da pasta e tecle enter. Se não existir a pasta, será criada automaticamente.</p>


<p>Exibirá uma informação solicitando o nome da pasta de trabalho onde o cenrário será criado. Digite o nome da pasta e tecle enter. Se não existir a pasta, será criada automaticamente.</p>

<p>Na sequência, aparecerá uma outra informação solicitando o nome da subpasta do cenário.</p>



<p>Digite o nome da subpasta e tecle enter. Se não existir será criada uma nova subspasta.</p>

<p>Em seguida exibirá uma informação solicitando o título (nome) do cenário.</p>


<p>Digite o nome e tecle enter. Se já existir o mesmo  nome, os arquivos serão sobrepostos, possibilitando a perda de implementações anteriores.</p>

<p>O obter sucesso na criação do novo cenário, será exibido uma estrutura de pastas e arquivos responsáveis para a automação.</p>


# Geração de testes baseados em cenários

<p>Nesta automação existem duas estruturas interdependentes que são as Features, onde se encontram os cenários de teste e os Tests, que são arquivos executores das automações.</p>
<p>Há um comando inline que implementa automaticamente os métodos desses executores baseados em seus cenários. </p>
<p>Primariamente o arquivo relacionado à Feature do executor de conter o cenário correto. Com isso poderá executar o comando cli:</p>

```
$ make generate-tests
```
<p>Aparecerá um prompt de comando solicitando o caminho do arquivo de cenário:</P>



<p>Digite o caminho relativo do cenário e tecle enter:</p>



<p>E digite o caminho relativo do arquivo de tests (executor) e tecle enter:</p>




<p>Observa-se que o métodos são criados. E em seguida deve realizar as implementações necessárias para a automação.</p>


# Gerar Teste a partir de um Cenário Mapeado

<p>Nesta automação existem duas estruturas interdependentes que são as Features, onde se encontram os cenários de teste e os Tests, que são arquivos executores das automações.</p>
<p>Há um comando inline que implementa automaticamente os métodos desses executores baseados em seus cenários. </p>
<p>Primariamente o arquivo relacionado à Feature do executor de conter o cenário correto. Com isso poderá executar o comando cli:</p>


```
$ make generate-tests-mapper
```

<p>Aparecerá um prompt de comando solicitando o caminho do arquivo de cenário:</P>



<p>Digite o caminho relativo do cenário e tecle enter:</p>



<p>E digite o caminho relativo do arquivo de tests (executor) e tecle enter:</p>




# Geração de testes baseados em cenários mapeados

<p>Digite o caminho relativo do cenário e tecle enter:</p>

<p>E digite o caminho relativo do arquivo de tests (executor) e tecle enter:</p>


<p>Ou poderá acionar o comando a partir do menu prompt.</p>


<p>Na pasta mappers será criado um arquivo JSON, onde será configurado as etapas dos testes.</p>


<p>Esse novo comando gerará métodos de testes contendo uma classe genérica na qual realizará um mapeamento a partir de arquivo JSON, onde conterá todas as instruções e interações da aplicação para cada etapa de um cenário.</p>


<p>Na imagem anterior, mostra da linha 11 à 15, a importação do arquivo json mapeado, e da instância da classe que executa a abstração do framework Playwright.</p>

<p>Em cada método de teste (etapa) é executado a instância da classe de mapeando conteúdo como método “run”, a injeção de dependência do Playwright,  a descrição da etapa e o caminho da pasta de screenshots.</p>



# Estrutura do JSON para o Cenário Mapeado

<p>Segue abaixo a estrutura LowCode do arquivo JSON para o mapeamento dos cenários.</p>


<p><strong>module_settings</strong>: caminho do módulo da classe que será utilizada para retorno de constantes e de variáveis de ambiente.
</p>

<p><strong>settings</strong>: a classe que será instanciada e na mesma poderá conter constantes com valores de variáveis de ambientes, massa de informações, métodos estáticos. Valor tipo string.
</p>

<p><strong>scenario</strong>: um atributo que contém uma lista de itens nos quais estarão configurados para os eventos e interações relacionados à cada etapa de um cenário de teste. Valor tipo String.
</p>

<p><strong>scenario.step:</strong>: Descrição da etapa de um cenário. Valor tipo string.</p>

<p><strong>scenario.screenshot</strong>: verifica se haverá print na tela sendo executada para a etapa atual. Valor tipo boolean true/false.</p>

<p><strong>scenario.order_shot</strong>: A ordem em que irá ser feito o print da tela. Essa ordem é definida antes ou após a execução do evento a ser executado durante o teste. Valor fixo tipo string “after”/”before”.</p>


<p><strong>scenario.time_stamp</strong>: Tempo de duração da etapa, facilitando a execução dos prints da mesma. Valor tipo inteiro e definido em segundos.</p>

<p><strong>scenario.executions</strong>: A lista de execuções contendo os eventos e interações que será emitidos durante a etapa atual. O Valor é uma lista de objetos contendo os seguintes atributos: attribute, values, index, type, event.</p>

<p><strong>scenario.executions.attribute</strong>: Atributos do elemento a ser interagido na execução atual. Valor é uma string contendo o caminho/identificação do atributo html. Exemplo : “input[placeholder:’Nome do Usuário’]”</p>

<p><strong>scenario.executions.values</strong>: Valor a ser inserido em campos existente no html da aplicação durante a execução da etapa atual. Pode ser de tipo variável. Pode conter valores descritos diretamente com exemplo: “teste@email.com”. Poder também ser utilizado alguma constante abstraída de uma classe externa referenciada com valor do atributo settings, como exemplo: settings.EMAIL.</p>

<p><strong>scenario.executions.index</strong>: Índice da posição do atributo referenciado em scenario.executions.attribute, pois poderá haver mais de um atributo com as mesmas configurações. O Valor é do tipo inteiro.</p>

<p><strong>scenario.executions.type</strong>: Tipo de dados do do elemento a ser inserido valores. Pode ser referenciado com str, int, boolean, float.</p>

<p><strong>scenario.executions.event</strong>: evento que o elemento html receberá, baseado na abstração do framework Playwright. segue abaixo a lista de eventos:</p>

<p style="padding-left: 20px;"><strong>navigate</strong>: Tentrar no endereço padrão estabelecido nas configurações de ambiente.</p>


<p style="padding-left: 20px;"><strong>navigate_to</strong>: Entrar no endereço padrão estabelecido no campo  scenario.executions.values. exemplo:</p>


<p style="padding-left: 20px;"><strong>set_timeout</strong>: Estabelece o tempo das chamadas das apis executadas durante a ação da etapa atual. Exmplo de configuração:</p>


<p style="padding-left: 20px;"><strong>input</strong>: Identifica que será inserido valores em um campo de formulário durante a etapa atual. Exemplo: </p>


<p style="padding-left: 20px;"><strong>click</strong>: Aciona cliques em elementos especificados. Exemplo: </p>


<p style="padding-left: 20px;"><strong>pop_up_download</strong>: Faz download de uma arquivo, abrindo em uma outra aba. Usado preferencialemente em arquivos que o browser consegue visualizá-los, como pdf, imagens, etc. Exemplo: </p>



<p style="padding-left: 20px;"><strong>select_options</strong>: Utilizado para selecionar itens em options de um select. Exemplo: </p>

<p>Em attribute será algum atributo do elemento select;</p>
<p>Em values o  label/texto que contem o item de option a ser selecionado;</p>
<p>Em event o comando select_options para identificar que é um dropdown utilizando select/options;</p>

# Estrutura Pipeline Schedule no Gitlab

<p>No arquivo .gitlab-ci.yml do projeto, deverá ter um container para cada pipeline schedule:</p>

<p>Observa-se, na figura acima, o que aciona os containers é o atributo rules, onde ocorre uma validação:</p>

<p>É validado uma variável de ambiente do pipeline CI_PIPELINE_SOURCE identificando que o gatilho da agenda foi
acionado e a outra variável, RUN_TIME_1, foi gerada, no momento da configuração do Pipeline Schedule.</p>
<p>No atributo de script é executada, em uma da opções, o comando do pytest que aciona uma lista de testes existentes em um arquivo TXT.</p>

<p>Esses arquivos de lista de testes, servem como uma espécie de orquestrador, contendo uma lista estratégica, de acordo com as regras de negócios a serem mostradas durante os teste. Contudo deverá conhecer as regras de negócio dos cenários que serão acionados. Seu caminho está localizado na para “assets/tmp/”</p>
<p>Já no console do gitlab, na opção de Pipeline Schedule, encontram-se todas a agendas configuradas atualmente:</p>

<p>Essas agendas podem ser editadas e também acionadas de forma manual. No entanto, convencionalmente, por serem agendas, na estrutura de intervalos é possível configurar o tempo a partir do formato de cron.</p>
<p>Abaixo mostra a estrutura de configuração de um Pipeline Schedule:</p>




# Gerando Evidências contendo a data/hora do sistema

<p>Cria imagens para evidências contendo a data e hora do sistema a partir dos screenshots dos cenários já existentes.</p>

<p>No menu principal utiliza o comando <b>S</b> com o título <b>Renderizar evidencias dos Screenshots</b>:</p>


<p>No campo <b>Digite o caminho relativo da pasta de origem das evidências</b>, insira o caminho relativo da pasta e tecle enter:</p>


<p>Automaticamente todas as imagens da pasta de origem será abertas e o sistema executará o print das imagens contendo a data do sistema:</p>


<p>Todas as imagens resultantes serão salvas dentro do diretório <b>evidences</b>:</p>


# Gerando execuções em lote nos cenários já existentes

<p>Criar execuções em lote para executar valores distintos em um mesmo cenário de teste existente.</p>

<p>No menu principal utiliza o comando <b>T</b> com o título <b>Gerar Testes em Lote a partir de um Cenário Mapeado</b>:</p>


<p>Aparecerá o submenu dos cenários em lote e para gerar um novo cenário digite o comando <b>L</b> com o título <b>Criando Cenários em Lote</b>:</p>


<p>No campo <b>Digite o título do teste em lote</b> insira um texto no qual ficará como título no menu  e tecle enter.</p>
<p>No campo <b>Digite o caminho relativo do teste de origem</b> insira o caminho relativo do teste de origem e tecle enter.</p>
<p>No campo <b>Digite o caminho relativo do mapa JSON de origem</b> insira o caminho relativo do mapa de origem e tecle enter.</p>


<p>No diretório <b>batches<b> estará dois subdiretŕios existentes: <b>data</b> e <b>mappers</b>:</p>


<p>O subdiretório <b>data</b> exibirá os valores que serão inseridos durante a execução em lote. Cada valor será definido por cada etapa do cenário e substituído por uma tag:</p>


<p>O subdiretório <b>mappers</b> exibirá o mapa lowcode do cenário, onde será inserido as tags para a mudanças dos valores relacinados ao arquivo dentro da subpasta <b>data</b>. Cada valor será definido por cada etapa do cenário e substituído por usa tag respectiva:</p>



<p>Para executar os testes insira o número respectivo no campo <b>Digite o número do cenário: 1</b> e tecle enter:</p>



