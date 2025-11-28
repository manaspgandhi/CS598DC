FROM craigwillis/cs598-hw5-base:v1
LABEL cs598_fdc=<manaspg2@illinois.edu>
RUN apt-get -y update && apt-get -y install graphviz
RUN pip install pandas rdflib lxml prov graphviz
WORKDIR /work