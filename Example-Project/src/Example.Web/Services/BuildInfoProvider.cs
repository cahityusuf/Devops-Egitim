using Example.Web.Models;

namespace Example.Web.Services;

public class BuildInfoProvider : IBuildInfoProvider
{
    private readonly IConfiguration _configuration;
    private readonly IWebHostEnvironment _environment;

    public BuildInfoProvider(IConfiguration configuration, IWebHostEnvironment environment)
    {
        _configuration = configuration;
        _environment = environment;
    }

    public BuildInfo GetBuildInfo() => new()
    {
        Version = ResolveVersion(_configuration["App:Version"]),
        Environment = _environment.EnvironmentName,
        MachineName = System.Environment.MachineName,
        ServerTimeUtc = DateTimeOffset.UtcNow
    };

    public static string ResolveVersion(string? configuredVersion)
        => string.IsNullOrWhiteSpace(configuredVersion) ? "local-dev" : configuredVersion.Trim();
}
