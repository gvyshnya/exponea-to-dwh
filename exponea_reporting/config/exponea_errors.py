EXPONEA_ERRORS = {
    200: 'The request is completed successfully.',
    400: 'The request is not JSON or the comma nd (or one of the commands in case of batch route) is invalid.',
    401: 'The request is unauthorized, or there are insufficient rights. You should check your authorization header. Check that the authorization type is correct (Basic/Token).',
    403: 'Forbidden access: The access keys used for authentication have been revoked.',
    404: 'The requested entity not found in your project. The ID does not exist.',
    429: 'The request reached rate limit.'
}
