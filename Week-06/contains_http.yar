rule ContainsHTTP
{
    strings:
        $http = "http"

    condition:
        $http
}