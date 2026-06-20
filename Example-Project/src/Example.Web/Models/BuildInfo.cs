namespace Example.Web.Models;

public class BuildInfo
{
    public required string Version { get; init; }
    public required string Environment { get; init; }
    public required string MachineName { get; init; }
    public DateTimeOffset ServerTimeUtc { get; init; }
}
