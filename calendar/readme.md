<h1> Calendar</h1>
<p>
  O objetivo desse projeto é realizar a extração dos dados de estado do site do IBGE VIA API e inserir esses dados em tabelas em bancos de dados para serem utilizados para analise de dados, desta forma estando consultando diretamente a origem das informações como referencia para o banco de dados, mitigando a existencia de registros manuais de dados por parte dos usuários.
</p>

<h2>Fonte de dados</h2>
<p>
  O site do <b> IBGE </b> conta com 2 APIs que armazenam e disponibilizam essas informações para consultas publicas, sendo elas as seguintes:
</p>
  <li>Fonte de informações por UF brasileira: https://servicodados.ibge.gov.br/api/v1/localidades/estados  </li>
  <li>Fonte de informações por Munícipio: https://servicodados.ibge.gov.br/api/v1/localidades/municipios  </li>

<h2>Definições de segurança de estabilidade</h2>
  <li>Proteção contra mudanças estruturais ou alterações nas tipagens de dados</li>
  <li>Tratamento de dados aninhados</li>
  <li>Validação de input de dados</li>

<h2>Confiabilidade e limites de rede</h2>
    <li> Validação da entrada de dados por meio do status HTTP para eventuais oscilações de rede e disponibilidade.</li>
    <li>Paginação de registros, mitigando inconsistência de dados</li>

<h2>Governança e controle de custos</h2>
     <li>Autenticações e outra informações devem estar armazenadas em algum serviço de cofre de senhas e se possível utilizar recursos como Entra ID(Azure)</li>
    <li>Termos de uso dos dados, se necessário seguindo as regras da LGPD</li>
    <li>Desempenho computacional</li>
  
<h2> Objetivo  </h2>
<p>
  O objetivo inicial é realizar a tabulação desses dados para consultas em multiplos contextos, além de realizar a implantação de metodos de segurança de dados de forma a possuir proteções para cenários de falhas. Além disso os dados terão um fluxo bem definido e com baixa latência de consumo.
</p>
  <h4>Próximos passos</h4>
  <p>
    <li> Identificar todas as origens de dados e as suas disponibilidades </li>
    <li> Realizar definição de arquitetura orientada a micro serviços sob demanda </li
  </p>
