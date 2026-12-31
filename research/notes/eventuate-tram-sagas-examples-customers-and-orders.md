# Long-lived operation

[eventuate-tram-sagas-examples-customers-and-orders · order-service/order-service-sagas/src/main/java/io/eventuate/examples/tram/sagas/customersandorders/orders/sagas/CreateOrderSaga.java](https://github.com/eventuate-tram/eventuate-tram-sagas-examples-customers-and-orders/blob/894f2dbbe9aba2be6129748b6bbf5f30356deb07/order-service/order-service-sagas/src/main/java/io/eventuate/examples/tram/sagas/customersandorders/orders/sagas/CreateOrderSaga.java)

Creation registers a local rejection handler. Reserving credit is a separate participant step before final local approval. A business outcome may require an explicit compensating action after a remote operation.

Retain an unresolved submission until provider lookup. A payroll cancellation can fail even if local editing has stopped.
